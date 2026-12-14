"""Tech@Home Covers, independent event-driven integration."""
import logging
from homeassistant.core import callback
from homeassistant.helpers import area_registry as ar, device_registry as dr, entity_registry as er, label_registry as lr, floor_registry as fr
from homeassistant.helpers.event import async_track_state_change_event
from .model import summarize, METRICS

DOMAIN = 'techathome_covers'
VERSION = '1.0.1'
PLATFORMS = ['sensor', 'binary_sensor']
_LOGGER = logging.getLogger(__name__)

async def async_setup_entry(hass, entry):
    engine = Engine(hass, entry.entry_id)
    entry.runtime_data = engine
    engine.refresh()
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    engine.start()
    return True

async def async_unload_entry(hass, entry):
    if await hass.config_entries.async_unload_platforms(entry, PLATFORMS):
        entry.runtime_data.stop()
        return True
    return False

class Engine:
    def __init__(self, hass, entry_id):
        self.hass, self.entry_id = hass, entry_id
        self.listeners, self.unsubs = [], []
        self.pending = self.state_unsub = None
        self.scopes, self.rows, self.data = {}, {}, {}
        self.structural_scopes = set()
        self.stopped = False

    @callback
    def start(self):
        for event in ('entity_registry_updated', 'device_registry_updated', 'area_registry_updated', 'floor_registry_updated', 'label_registry_updated', 'homeassistant_started'):
            self.unsubs.append(self.hass.bus.async_listen(event, self.schedule))
        self.refresh()

    @callback
    def stop(self):
        self.stopped = True
        for unsub in self.unsubs:
            unsub()
        if self.state_unsub:
            self.state_unsub()
        if self.pending:
            self.pending.cancel()
        self.listeners.clear()

    @callback
    def schedule(self, event):
        if event.event_type == 'entity_registry_updated' and not event.data.get('entity_id', '').startswith('cover.'):
            return
        if not self.stopped and self.pending is None:
            self.pending = self.hass.loop.call_soon(self.refresh)

    @callback
    def refresh(self):
        self.pending = None
        if self.stopped:
            return
        labels = {l.label_id for l in lr.async_get(self.hass).async_list_labels() if l.name.strip().casefold() == 'cover'}
        areas = {a.id:a for a in ar.async_get(self.hass).async_list_areas()}
        floors = {f.floor_id:f.name for f in fr.async_get(self.hass).async_list_floors()}
        self.structural_scopes = {'area:'+a for a in areas} | {'floor:'+f for f in floors}
        self.area_floors = {a.id:a.floor_id for a in areas.values() if a.floor_id in floors}
        self.cleanup(areas, floors)
        devices = dr.async_get(self.hass)
        scopes = {'global':'Global', **{'floor:'+f:n for f,n in floors.items()}}
        rows = {}
        # Preserve already-discovered empty areas through restarts, while not creating all empty areas.
        for item in er.async_entries_for_config_entry(er.async_get(self.hass), self.entry_id):
            scope = item.unique_id.rpartition(':')[0]
            if item.platform == DOMAIN and scope.startswith('area:') and scope in self.structural_scopes:
                scopes[scope] = areas[scope[5:]].name
        for e in er.async_get(self.hass).entities.values():
            if e.domain != 'cover' or e.disabled_by is not None or not labels.intersection(e.labels):
                continue
            device = devices.async_get(e.device_id) if e.device_id else None
            area = e.area_id or (device.area_id if device else None)
            area = area if area in areas else None
            rows[e.entity_id] = area
            if area:
                scopes['area:'+area] = areas[area].name
        if set(rows) != set(self.rows) or self.state_unsub is None:
            if self.state_unsub:
                self.state_unsub()
            self.state_unsub = async_track_state_change_event(self.hass, list(rows), self.state_changed) if rows else None
        self.rows, self.scopes = rows, scopes
        self.calculate()

    @callback
    def cleanup(self, areas, floors):
        registry = er.async_get(self.hass)
        for item in list(er.async_entries_for_config_entry(registry, self.entry_id)):
            scope, sep, metric = item.unique_id.rpartition(':')
            allowed = METRICS if item.domain == 'sensor' else ('open',) if item.domain == 'binary_sensor' else ()
            if item.platform == DOMAIN and sep and scope.startswith(('area:', 'floor:')) and metric in allowed and scope not in self.structural_scopes:
                registry.async_remove(item.entity_id)
        devices = dr.async_get(self.hass)
        for device in list(dr.async_entries_for_config_entry(devices, self.entry_id)):
            if device.config_entries != {self.entry_id} or device.connections or len(device.identifiers) != 1:
                continue
            domain, scope = next(iter(device.identifiers))
            if domain != DOMAIN or not scope.startswith(('area:', 'floor:')):
                continue
            if scope not in self.structural_scopes:
                if any(e.device_id == device.id for e in registry.entities.values()) or any(d.via_device_id == device.id for d in devices.devices.values()):
                    continue
                devices.async_remove_device(device.id)
            else:
                name = floors[scope[6:]] if scope.startswith('floor:') else areas[scope[5:]].name
                target = 'Tech@Home Covers - '+name
                if device.name != target:
                    devices.async_update_device(device.id, name=target)

    @callback
    def state_changed(self, event):
        old, new = event.data.get('old_state'), event.data.get('new_state')
        # Position changes can occur without a change of state string.
        if old is None or new is None or old.state != new.state or old.attributes.get('current_position') != new.attributes.get('current_position'):
            self.calculate()

    @callback
    def calculate(self):
        buckets = {k:[] for k in self.scopes}
        for eid, area in self.rows.items():
            st = self.hass.states.get(eid)
            row = (st.state, st.attributes.get('current_position')) if st else ('unknown', None)
            buckets['global'].append(row)
            if area:
                buckets['area:'+area].append(row)
                if floor := self.area_floors.get(area):
                    buckets['floor:'+floor].append(row)
        self.data = {k:summarize(v) for k,v in buckets.items()}
        g = self.data['global']
        self.diagnostics = {'no_area':sum(a is None for a in self.rows.values()), 'no_floor':sum(a not in self.area_floors for a in self.rows.values()), 'position_known':g['position_known'], 'availability_percentage':round(100*(g['total']-g['unavailable'])/g['total'],1) if g['total'] else 0}
        for listener in tuple(self.listeners):
            listener()

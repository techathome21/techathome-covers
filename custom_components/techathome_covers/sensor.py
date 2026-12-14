from homeassistant.components.sensor import SensorEntity
from homeassistant.helpers.entity import EntityCategory
from .entities import CoversEntity, setup_dynamic
from .model import METRICS, EXTRA, status

class CoversSensor(CoversEntity, SensorEntity):
    def __init__(self, engine, scope, metric):
        super().__init__(engine,scope,metric,'sensor')
        if metric in ('unavailable', *EXTRA):
            self._attr_entity_category = EntityCategory.DIAGNOSTIC
        if metric in ('position_average','availability_percentage'):
            self._attr_native_unit_of_measurement = '%'
    @property
    def native_value(self):
        if not self.available:
            return None
        if self.metric in EXTRA:
            return self.engine.diagnostics[self.metric]
        d = self.engine.data[self.scope]
        return status(d) if self.metric == 'status' else d[self.metric]

async def async_setup_entry(hass, entry, async_add_entities):
    setup_dynamic(entry.runtime_data,async_add_entities,CoversSensor,METRICS,EXTRA)

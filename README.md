# Tech@Home Covers V1.0.0 — Stable

Independent event-driven Home Assistant cover monitoring integration, based on Tech@Home Lighting V1.1.3. Stable baseline approved by the maintainer on 2026-12-14. See LAB_VALIDATION_1.0.0.md for observed versus accepted tests.

## Installation
Copy `custom_components/techathome_covers` to `/config/custom_components/techathome_covers`, restart HA and add Tech@Home Covers under Settings → Devices & services. Apply the label Cover directly to cover entities (case-insensitive). Do not label groups and their members simultaneously. Entity area takes precedence over device area. All cover device classes are eligible. Proposed minimum HA version: 2026.11.0.

## Contract
Global, area and floor: `sensor.techathome_covers_<metric>`, `sensor.techathome_covers_area_<area_id>_<metric>`, `sensor.techathome_covers_floor_<floor_id>_<metric>` (slugified native IDs). Metrics: total, open, closed, opening, closing, unavailable, position_average, status. Binary sensor open is true only when at least one cover reports open. States are mutually exclusive. Average includes only valid numeric positions of available covers; 0 closed, 100 open; unknown positions are not inferred. Status text is Portuguese. Global diagnostics: no_area, no_floor, position_known, availability_percentage. Empty floors and previously discovered areas retain zero counters. Attributes: scope, area_id, area_name, floor_id, floor_name.

## Lifecycle
Cleanup is limited to integration-owned entries for deleted native scopes. Empty exclusively owned virtual devices without connections or dependents can be removed. Generated device names follow native names. Removing a label does not delete an existing scope.

## Tests
Run `python -m unittest discover -s tests -v`. The maintainer accepted remaining integration tests without requiring individual execution. HACS metadata is included; HACS installation and official listing have not been verified. Home Card integration is a separate development.

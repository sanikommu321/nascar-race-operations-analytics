# Data dictionary

| Field | Meaning | Type |
|---|---|---|
| `race_id` | Unique race identifier | string |
| `race_date` | Date of race | date |
| `track` | Race venue | string |
| `surface_code` | Source surface classification code | string |
| `starting_position` | Starting position | integer |
| `finish_position` | Final position | integer |
| `laps_completed` | Laps completed by the driver | integer |
| `running_status` | Source finishing/running status | string |
| `laps_led` | Laps led by the driver | integer |
| `points` | Original points field from the source file; retained for lineage, not presented as an official current NASCAR standings calculation | numeric |
| `season` | NASCAR season | integer |
| `race_number` | Race number within season | integer |
| `position_change` | Starting position minus finish position | integer |
| `did_not_finish` | True when source status is not `running` | boolean |


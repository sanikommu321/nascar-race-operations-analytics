# Data dictionary

| Field | Meaning | Type |
|---|---|---|
| `race_id` | Unique race identifier | string |
| `race_date` | Date of race | date |
| `track` | Race venue | string |
| `track_type` | Operational classification of venue | string |
| `driver_id` | Stable driver identifier | string |
| `starting_position` | Starting position | integer |
| `finish_position` | Final position | integer |
| `points` | Championship points earned | numeric |
| `pit_stop_count` | Number of pit stops | integer |
| `avg_pit_stop_seconds` | Average pit-stop duration | numeric |
| `cautions_laps` | Laps run under caution | integer |
| `scheduled_laps` | Scheduled race laps | integer |
| `position_change` | Starting position minus finish position | integer |
| `caution_rate` | Caution laps divided by scheduled laps | decimal |
| `operational_alert` | True when average pit stop is at least 15 seconds | boolean |


## Pilot frame selection

The pilot covers 20 frames: 5 per clip, spread evenly over time. Frame numbers are job frame indices in the CVAT task `train_5fps_v0` (145 frames, sorted by file name). The file name shown in CVAT is checked before correcting each frame.

| Clip | Frame range in task | Pilot frames (5 per clip) |
|---|---|---|
| A | 0-39 | 3, 12, 20, 28, 37 |
| B | 40-64 | 42, 49, 54, 59, 63 |
| C | 65-104 | 67, 76, 85, 94, 102 |
| D | 105-144 | 107, 116, 125, 134, 143 |

Selection rule: evenly spaced in time, including at least one dense frame per clip. Hard frames are not skipped, so the pilot reflects real effort per frame.

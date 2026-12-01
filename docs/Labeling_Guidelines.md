# Labeling guidelines (vehicle detection)

Version 1.0, 2026-11-30. Updated after the pilot (see changelog at the end).

## 1. Goal
One class, `vehicle`. Labels are used to train and measure a small detector on aerial footage. The priority is consistent, tight boxes; small far-away vehicles matter as much as large near ones.

## 2. Class definition
Label as `vehicle`: cars, vans, SUVs, pickups, trucks, buses, taxis, emergency vehicles.
Do not label: motorcycles, scooters, bicycles, pedestrians, trams, construction machinery. These are known limitations, listed in the README.

## 3. Starting point
Every frame is pre-labelled with v0 (YOLO11x + SAHI, low confidence threshold). Do not delete all boxes and redraw. For each frame: review the boxes, then remove wrong ones, fix inexact ones and add missed ones. v0 stays unchanged in `labels/v0/`; corrected labels are exported as `labels/v1/`.

## 4. Box rules
- Use the Rectangle tool, label `vehicle`.
- The box is tight around the visible vehicle body, including the roof and the visible side. Do not include its shadow.
- One vehicle, one box. A truck and its trailer (articulated vehicle) are one box.
- Boxes of neighbouring vehicles may overlap slightly. Do not merge two vehicles into one box.

## 5. Minimum size
Label a vehicle only if its box is at least about 8 px on the longer side in the original frame. Smaller objects are not labelled, and a v0 box on such an object is removed (reason: below_min_size).

## 6. Occlusion and frame edges
- Visible 50% or more: label it. Draw the box around the visible part. If it is partly hidden by another object (bridge, tree, another vehicle), set the Occluded flag.
- Visible less than 50%: do not label.
- Vehicles cut by the frame edge follow the same 50% rule.

## 7. Parked and stopped vehicles
Label them in the same way as moving vehicles.

## 8. Doubtful cases
If it is unclear whether something is a vehicle, do not label it and note the clip and frame in the log with reason `unsure`. Do not guess. The same rules apply to every clip.

## 9. Correction actions and reason codes
| Action | Reason code | Meaning |
|---|---|---|
| add | small_missed | A small or distant vehicle that v0 missed |
| add | occluded_missed | A partly hidden vehicle that v0 missed |
| add | other_missed | Any other missed vehicle |
| remove | shadow_fp | Shadow detected as a vehicle |
| remove | marking_fp | Road marking or road object detected as a vehicle |
| remove | non_vehicle_fp | Roof, container or other non-vehicle |
| remove | motorbike | Motorcycle or scooter (not in class) |
| remove | duplicate | Two boxes on the same vehicle |
| remove | below_min_size | Object smaller than the minimum size |
| fix | loose_box | Box too large or shifted |
| fix | merged_boxes | One box covers two vehicles (split it) |
| fix | split_box | One vehicle covered by two boxes (merge them) |

## 10. Review order
1. Far field (small vehicles missed by v0).
2. Shadows and road markings (false positives).
3. Trucks with trailers.
4. Dense groups of vehicles.
Then one quick pass over the whole frame.

## 11. Logging
After each frame, add one row to the corrections log (Google Sheet, exported to `logs/corrections_log.csv`): clip, frame, added, removed, fixed, main_reason, time_min. Counts in the log are approximate. Exact counts are computed later by comparing v0 and v1.
Distance bands are not assigned during annotation; they are computed from box size afterwards.

## 12. Versions and eval clip
v0 is never edited. v1 is the corrected version. The eval clip is labelled with the same process and the same rules, and corrected independently of any results of the detector that is trained here.

## 13. Tool settings (CVAT)
Rectangle tool, label `vehicle`, maximum image quality. Save the job (Cmd+S) before leaving a frame range or closing the tab.

## Changelog
- 1.0 (2026-11-30): initial version.

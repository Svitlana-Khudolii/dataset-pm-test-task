# Labelling guidelines – aerial vehicle detection

**Version:** 1.1 (final)
**Tool:** CVAT Online, YOLO 1.1 import/export
**Applies to:** training frames (A–D) and both eval clips (c3, c2). The same rules were used everywhere; they were not changed after I saw any model result on eval (rule 1).

## 1. Goal

Draw one box around every vehicle in an aerial frame, starting from the model's pre-labels (v0). The result (v1) is the ground truth for training and evaluation. The rules below make two people label the same frame in the same way.

## 2. Class

There is **one class: `vehicle`**.

It includes cars, vans, pickups, buses and trucks. The model's `car`, `bus` and `truck` pre-labels are merged into this class.

## 3. What to label

| Situation | Decision |
|---|---|
| Moving or parked cars, vans, pickups, buses, trucks | **Label.** Parked vehicles count, also in car parks. |
| **Tiny or blurry vehicle** | **Label.** There is **no minimum box size**. Skip a blob only if it is clearly not a vehicle. |
| **Vehicle with a trailer or load** (boat, house, crane, lorry/semi-trailer) | **One box** around the whole vehicle with its trailer or load. |
| Auto rickshaw (three wheels, covered passenger seat) | **Label.** |
| Cycle rickshaw (covered passenger seat) | **Label.** |
| Vehicle partly hidden (trees, bridges, other vehicles) | Label the visible part if at least about half of the vehicle is visible, or its shape is still clear. |
| Vehicle cut by the frame edge | Label the visible part with the same visibility rule. |

## 4. What not to label

| Situation | Decision |
|---|---|
| **Two-wheelers: bicycles, scooters, motorcycles** | **Do not label.** Training clip D has very many of them, and labelling all would not fit the time limit. One clear rule is easier to keep than a size or count rule. |
| People, pedestrians, cyclists | Do not label. |
| Roofs, shadows, road markings, containers, signs | Do not label (these are common false positives of the model). |

**Exception to the two-wheeler rule:** rickshaws (see section 3). They carry a passenger in a covered seat, like a small car.

## 5. How to draw the box

- **Tight box** around the whole vehicle: the body, and the trailer or load when there is one.
- **Do not** include the vehicle's shadow.
- **One vehicle = one box.** Delete duplicates. Do not merge two neighbouring cars into one box and do not split one vehicle into two.
- Boxes of different vehicles may overlap when the vehicles overlap in the picture.
- **No minimum size**: tiny vehicles get a box too.

## 6. Correction workflow (per frame)

1. **Delete** wrong boxes (roofs, shadows, markings, two-wheelers, duplicates).
2. **Fix** boxes that are loose, merged or split.
3. **Add** missing vehicles (the model misses many small and partly hidden ones).
4. Look at the whole frame once more before moving on.
5. Keep time per frame (minutes) in the log.

Do not change the guideline while labelling eval. If a case is unclear, apply the closest rule and note it in the log.

## 7. Correction log and reason codes

Each fix on the training frames gets one reason code in `logs/corrections_log.csv`. For the eval clips only totals were kept (no reason codes, to save time).

| Code | Meaning |
|---|---|
| `small_missed` | the model missed a small vehicle (added) |
| `occluded_missed` | the model missed a partly hidden vehicle (added) |
| `other_missed` | the model missed a vehicle for another reason (added) |
| `shadow_fp` | box on a shadow (removed) |
| `marking_fp` | box on a road marking (removed) |
| `non_vehicle_fp` | box on another object, such as a roof or container (removed) |
| `motorbike` | box on any two-wheeler, which is not labelled (removed) |
| `duplicate` | second box on the same vehicle (removed) |
| `loose_box` | box too big or shifted (fixed) |
| `merged_boxes` | one box on two vehicles (fixed, split) |
| `split_box` | one vehicle covered by two boxes (fixed, merged) |
| `below_min_size` | **not used since v1.1**, because there is no minimum size |

## 8. Versions

- **v0** = raw model output. Never edited.
- **v1** = after human correction.
- **v1_reviewed** = only the frames I reviewed (used for training).

## 9. Changes against the first draft

The first draft (written before labelling) differed in these points:

| Topic | First draft | This version |
|---|---|---|
| Minimum box size | about 8 px | **none** |
| Vehicle with trailer or load | not defined | **one box** |
| Motorcycles / scooters | excluded | excluded, now with the explicit rickshaw exception |
| Rickshaws | not defined | **labelled** |
| Code `below_min_size` | used | no longer used |

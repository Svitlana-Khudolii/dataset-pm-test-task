# Decisions log

| Date | Decision | Reason |
|---|---|---|
| 2026-11-30 | The eval clip is used only for the final measurement. Checkpoint, confidence threshold and training length are chosen on training data only. | Rule 1 of the task; prevents tuning on eval results. |
| 2026-11-30 | The provided eval file ("wrong") is replaced. It is a top-down portrait video (9:16) with few vehicles and no distance gradient. Candidate: Pexels 32179597 as in the brief, to be confirmed visually. | Rule 4: both distance bands need data. Decision taken before any model run. |
| 2026-11-30 | Training frames sampled at 5 fps from clips A-D (clip C not trimmed, the sky segment is under 1 s). | Neighbouring native frames are almost identical; 5 fps keeps motion and variety while cutting annotation time. |
| 2026-11-30 | About 145 frames are selected for annotation (A 40, B 25, C 40, D 40), evenly spaced in time. | Annotation time is limited; a representative sample is reviewed instead of every frame. |
| 2026-11-30 | Validation set is taken later from the corrected training clips (time blocks, never random frames). The eval clip is never used for validation. | Rule 1: all decisions are made on training data; time blocks avoid leakage between neighbouring frames. |
| 2026-11-30 | v0 pre-labels: YOLO11x (COCO weights) + SAHI tiles 640 px, overlap 0.25, confidence 0.15; car/bus/truck merged into `vehicle`. | Rule 2 (labels start from a model), rule 3 (no aerial datasets). Low threshold for high recall: removing false positives is cheaper than finding missed vehicles. |
| 2026-11-30 | Motorcycles and scooters are not labelled. | Dense scooter traffic in clip D would dominate annotation time; different object for the target task. Listed as a known limitation. |
| 2026-11-30 | Annotation tool: CVAT Online Free instead of Label Studio Starter Cloud. | Starter Cloud trial requires an organization email. Free plan allows 3 tasks, so all training clips are in one task. |
| 2026-11-30 | v0 is saved unchanged in `labels/v0/` before any correction. Corrections go to `labels/v1/`. | Allows counting added, removed and fixed boxes (rule 2). |
| 2026-11-30 | Pilot completed: 20 frames (5 per clip), 49.6 min in total, 2.5 min per frame on average (A 3.1, B 2.0, C 1.8, D 3.1). | Used to size the remaining annotation work. |
| 2026-11-30 | Pilot shows that the v0 error profile depends on the scene: missed small vehicles in clip A (125 added, 1 removed), false positives and loose boxes in clips C and D (38 and 74 removed). | Guides where review effort goes and what the README reports about v0. |
| 2026-11-30 | Manual annotation effort is estimated from the 20-frame pilot at about 2.5 min per frame (A 3.1, B 2.0, C 1.8, D 3.1), i.e. about 5.3 h for the remaining 125 frames. To fit the time limit, I will manually annotate 40 more training frames (about 1.7 h) instead of all of them, giving 60 reviewed frames in total (A 13, B 13, C 17, D 17). |
| 2026-11-30 | Only reviewed (corrected) frames will be used for training; frames that were not reviewed and still contain raw v0 boxes will be excluded. | Raw v0 has systematic errors (missed small vehicles in A, scooters and false positives in C and D); training on them would copy the errors. |
| 2026-12-01 | Annotation of the training frames is completed and v1 is exported from CVAT (YOLO 1.1) to `labels/v1/`. Only the 60 reviewed frames (listed in the corrections log) will be used for training. | Rule 2: v0 saved unchanged, v1 is the corrected version. Unreviewed frames still contain raw v0 boxes. |
| 2026-12-01 | Eval clip = Pexels 16808876: real oblique traffic footage covers both distance bands via per-box pixel size | chosen before any model results (following Rule 1).
| 2026-12-01 | Dropped Pexels 32179597 and "eval - wrong" | synthetic-looking, constant height, ~6 cars. |
| 2026-12-01 | Eval c3 has only 6 GT boxes in 200–400 m (42 of 47 far v0 boxes were cyclists/false positives). | Per rule 4, added second eval clip Pexels 16808869 (c2, cars ≈45–50 px in 4K ≈ 220–270 m). Decision based on label coverage, before any detector results. |
| 2026-12-01 | v0 pre-labels: YOLO11x + SAHI (GPU) for training clips and eval c3; YOLO11m + SAHI (CPU) for eval c2 | because the free GPU quota ran out. Both are general COCO-pretrained models (allowed by rule 3). All eval labels were corrected by a human, so the evaluated model never saw v0.



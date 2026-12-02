# Decisions log

Every decision that shaped the data, the labels, the evaluation and the model. Work period: 30 Nov – 1 Dec 2026, within the 2-day / 8-hour limit.
Rules are the six rules of the brief: **R1** eval stays out of every decision · **R2** labels start from a model · **R3** no ready-made aerial datasets (general pretrained weights allowed) · **R4** both distance bands need data · **R5** fewer than 500,000 parameters · **R6** README max 4 pages, logs in separate files.

## A. Setup and data

| # | Decision | Reason | Impact / evidence |
|---|---|---|---|
| A1 | Keep a GitHub repo with code, labels and logs. Videos and frames are **not** in the repo (`.gitignore`); originals stay on Google Drive. | Videos are large (GitHub file limit 100 MB); the repo must stay small and reproducible. | `.gitignore`, `DATA.md` |
| A2 | Extract frames at **5 fps**. | Enough variety between frames without hundreds of near-identical images; keeps manual correction affordable. | 457 frames: A 96, B 156, C 83, D 122 |
| A3 | Do **not** trim clip C. | The part that could be cut is under one second; trimming gains nothing. | `DATA.md` |
| A4 | Build `data/manifest.csv` with perceptual-hash de-duplication (threshold 6). | Neighbouring frames are almost the same; the manifest documents every frame and avoids duplicates. | `src/make_manifest.py` (re-written for the repo from the documented parameters; `data/manifest.csv` is the original output) |
| A5 | Pre-label **145 frames** spread evenly over the clips (A 40, B 25, C 40, D 40). | Even spread covers each clip from start to end; B has light traffic, so it got fewer frames. | `logs/selected_frames.csv` |
| A6 | Record sources and video parameters (resolution, aspect ratio, FPS, duration, frames extracted) in `DATA.md`. | A new person must be able to find every clip and see how it was prepared. | `DATA.md` |
| A7 | Keep helper scripts in `src/` and notebooks in `notebooks/`, numbered in run order (01–07). | A reviewer can follow the pipeline step by step. | `src/README.md`, `notebooks/README.md` |

## B. Labelling

| # | Decision | Reason | Impact / evidence |
|---|---|---|---|
| B1 | Use **CVAT Online (free)** for correction. | Works in the browser, imports/exports YOLO 1.1, shows pre-labels. Label Studio Starter Cloud needs an organisation email and the free Community version needs a terminal install. | Free-plan limits (3 tasks, 1 GB, annotation-only export) were planned for: one training task, one task per eval clip. |
| B2 | **One class: `vehicle`**. Merge `car`, `bus`, `truck`. | The brief asks for "vehicles"; one class keeps the labelling rule simple. | `Labeling_Guidelines.md` |
| B3 | **v0 labels = COCO YOLO11x + SAHI tiles** (640 px, overlap 0.25, confidence 0.15). v0 is never edited. | R2: labels start from a model. Tiles help find small cars; the low threshold favours recall, humans remove the false boxes. General COCO weights are allowed by R3. | `labels/v0/` |
| B4 | **Versions:** v0 = raw model, v1 = human-corrected, v1_reviewed = only reviewed frames. | Keeps the model's work and the human's work separate and countable. | `labels/` |
| B5 | Write the guideline **before** correcting frames and keep reason codes for every fix. | Same rules for every frame; reason codes show what the model gets wrong. | `docs/Labeling_Guidelines.md` |
| B6 | Keep the correction log in a Google Sheet during labelling, then export to CSV in the repo. | A sheet is fast to fill in while labelling; the CSV makes it versioned and reviewable. | `logs/corrections_log.csv` |
| B7 | **Do not label motorcycles and other two-wheelers.** | Clip D has very many of them; labelling them all would not fit the time limit. | `Labeling_Guidelines.md` section 4 |
| B8 | **Exception: rickshaws** (auto rickshaw, cycle rickshaw) are labelled. | They carry a passenger in a covered seat, like a small car. | `Labeling_Guidelines.md` section 3 |
| B9 | **No minimum box size.** | If a vehicle is visible it counts; a size threshold would hide small far vehicles, which the far band needs. | Replaces "about 8 px" of the first draft |
| B10 | A vehicle with a trailer or load (boat, house, crane, lorry) gets **one box**. | One physical vehicle should be one object; avoids splitting trailers from cabs. | `Labeling_Guidelines.md` section 3 |
| B11 | Run a **pilot on 20 frames** (5 per clip) and time it. | Find out how long correction takes and where the guideline is unclear, before committing the time budget. | A 125 / 1 / 6, B 22 / 12 / 15, C 7 / 38 / 33, D 27 / 74 / 43 (added / removed / fixed); 3.14, 1.97, 1.75, 3.07 min per frame |
| B12 | **Review only 60 of 145 frames** (about 2.5 hours): A 13, B 13, C 17, D 17. Use only reviewed frames for training. | The pilot averaged about 2.5 min per frame; all 145 frames would need about 6 hours. | v0 1,459 boxes → v1 1,648 boxes on the 60 frames; `logs/reviewed_frames.csv`, `logs/not_reviewed_frames.csv` |
| B13 | Eval labels use the **same guideline and the same process** as training. No reason codes for eval. | R2 and fair comparison; reason codes were dropped to save time. | Totals only for eval |

## C. Eval clips

| # | Decision | Reason | Impact / evidence |
|---|---|---|---|
| C1 | **Drop the eval clip from the brief** (Pexels 32179597). | Looks synthetic, vertical (9:16), only 6 cars, one constant close-range car size, so no 200–400 m data (R4). The "synthetic" point is my visual judgement, not verified. | `README.md` section 2 |
| C2 | Do not use the candidates `eval_2`, `eval_3`, `eval_A` (all vertical 9:16, top-down at about 70 m). | Near band only. | Checked on 10 frames per clip |
| C3 | Do not use candidates 16679764, 16808891, c365ce3f-16693011. | 16679764 is top-down and near band only; 16808891 is mostly parked cars at dusk and near band; c365ce3f-16693011 has only 1–2 cars. | Checked on 10 frames per clip, car size measured on full-resolution frames |
| C4 | **Eval c3** = Pexels 16808876 (oblique, near band), 30 evenly spaced frames. | Real footage with moving traffic, 16:9 like training. Chosen before any model result. | 84 frames extracted, 30 labelled |
| C5 | **Add eval c2** = Pexels 16808869 (oblique, far band), 20 frames. | After labelling, c3 had only **6** ground-truth boxes at 200–400 m (42 of 47 far v0 boxes were removed as false positives). R4 requires data in both bands. c2 has cars ≈ 45–50 px in 4K. | Decided from label coverage, before detector results (R1). 78 frames extracted, 20 labelled |
| C6 | **c2 pre-labels from YOLO11m on CPU** instead of YOLO11x. | The free GPU quota ran out; YOLO11x is too slow on CPU for 4K frames. Still a general COCO model (R3) corrected by a human (R2). | Possible small difference in correction effort between c3 and c2 |
| C7 | Count eval changes (added / removed / fixed) by automatic v0 vs v1 comparison: same object if IoU ≥ 0.5, unchanged if IoU ≥ 0.9. | Objective and fast. | c3: 693 → 444 boxes; 272 unchanged, 96 fixed, 325 removed, 76 added; about 1 hour. Not computed for c2 |

## D. Distance bands

| # | Decision | Reason | Impact / evidence |
|---|---|---|---|
| D1 | Estimate distance from the car's size in pixels: `distance = f_px × car_length / length_px`. | The videos have no distance data. | `README.md` section 5.2 |
| D2 | **Assumptions:** diagonal field of view 84° (f ≈ 2,447 px at 4K), car length 4.5 m, longer box side as car length. | The FOV is not in the files; these are typical values. All are guesses and stated as such. | 200–400 m ⇒ car 28–55 px long in 4K |
| D3 | Assign the band **per box** (label by its own size, prediction by its own size), not per clip. | One oblique clip contains both near and far vehicles. | `logs/metrics_by_band.csv` |
| D4 | Accept known biases: oblique view makes cars look shorter (distance over-estimated); vans and trucks look closer than they are. | No better source of distance available in the time limit. | Bands are a rough sort by size, not exact distances |

## E. Model and training

| # | Decision | Reason | Impact / evidence |
|---|---|---|---|
| E1 | **YOLO11 architecture, width 0.07, depth 0.5, trained from scratch: 405,115 parameters** (402,509 fused). | R5 (< 500,000). A short script tried widths and picked the largest under the limit. A reduced width cannot load standard pretrained weights. | Standard YOLO11n has 2,590,035 parameters. `logs/model_info.json` |
| E2 | Fix a bug in the first architecture search (the config file name made the library load its stock model, so no candidate was under the limit). | Found when the search returned an empty list. | New file name for the generated config |
| E3 | Cut each 4K frame into **1280 px tiles at original resolution**. | Small cars keep their pixel size. | `train_detector_kaggle.ipynb` |
| E4 | **Validation = last 20 % in time of each training clip** (48 train / 12 val frames). Validation is **not** eval. | R1: eval must not take part in any decision, including choosing the best checkpoint. | Val: P 0.693, R 0.585, mAP50 0.643, mAP50-95 0.392 |
| E5 | Train on **Kaggle (GPU)**; use Colab for pre-labels and evaluation. | The free Colab GPU quota ran out. | Notebooks in `notebooks/` |

## F. Evaluation

| # | Decision | Reason | Impact / evidence |
|---|---|---|---|
| F1 | **Fix confidence 0.25 and IoU 0.5 before looking at eval.** | R1: no tuning on eval. 0.25 is the library default. | `README.md` section 5.1 |
| F2 | Run eval **once** and report the first result. | R1. | Detection rate 0.088 (0–200 m) and 0.004 (200–400 m) |
| F3 | Run eval on **Colab CPU**. | The small model is fast enough; no GPU needed. | `eval_metrics.ipynb` |
| F4 | **Check that the pipeline is not broken** by running the same inference and matching code on 12 validation frames from the training clips. | Large gap between validation and eval scores; needed to separate a code bug from poor generalisation. | Recall 0.589 on validation frames vs 0.585 during training ⇒ not a code bug |
| F5 | Report the failure honestly and explain likely reasons. | The task rewards honest metrics, not accuracy. | `README.md` section 6 |
| F6 | **False alarms per minute** = false positives per analysed frame × 5 fps × 60; **time to first detection** measured on sampled frames. | Eval frames are a subsample, so these are extrapolations and have the sampling step (0.4–0.8 s) as resolution. | Stated under the metrics table |

## G. Reporting

| # | Decision | Reason | Impact / evidence |
|---|---|---|---|
| G1 | README max 4 pages (R6); logs, labels and metrics in separate files. | R6. | `logs/`, `labels/` |
| G2 | The README states what was **not** done and what the simpler alternative was: reason codes and exact counts for eval, tracking, FOV sensitivity. | Limited time; honesty about gaps. | `README.md` section 8 |
| G3 | State the use of AI: Claude guided the work step by step, wrote the notebooks and helped draft the documents; I did the labelling corrections, ran the notebooks and approved every decision. | Transparency. | `README.md` section 9 |
| G4 | Make the demo video as **ground truth (left) vs prediction (right) on the 30 labelled c3 frames**, not as a continuous clip; c2 is left out. | Only labelled frames have ground truth; c3 is enough to show the result in limited time. | `notebooks/07_demo_video.ipynb`; [video](https://drive.google.com/file/d/1jWPwsZVyvsTNobJ9lgEq8fjGYd9LUfE7/view?usp=drive_link) |

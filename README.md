# Dataset PM – CV test task (Aerial vehicle detection)

## 1. Summary

**Role:** Dataset program manager.

**Focus:** Data sources, sampling, processing, annotation tool, labelling rules, documentation, transparent operational metrics, not model accuracy.

**Result:**
(a) Data analysed and preselected, processed, labelled, and used for model training and evaluation.
(b) A 405k-parameter detector trained from scratch on 60 human-corrected frames. It reaches mAP50 0.64 on held-out frames of the training clips, but failed to generalise to the eval clips (detection rate 0.09 at 0–200 m, 0.004 at 200–400 m). I believe the cause is limited, narrow training data rather than a code bug (section 6).

## 2. Data

| Role | Scene | Aspect ratio | Notes |
|---|---|---|---|
| train A | highway interchange | 16:9 | 96 frames extracted, 40 pre-labelled, 13 reviewed; median car length in labels: A 15 px |
| train B | rural highway, light traffic | 16:9 | 156 frames extracted, 25 pre-labelled, 13 reviewed; median car length in labels: B 35 px |
| train C | simple highway, top-down | 16:9 | 83 frames extracted, 40 pre-labelled, 17 reviewed; median car length in labels: C 70 px |
| train D | urban intersection | 16:9 | 122 frames extracted, 40 pre-labelled, 17 reviewed; median car length in labels: D 120 px |
| eval | city highway, daytime | 9:16 | **dropped:** synthetic-looking; vertical; only 6 cars; constant close-range, no 200–400 m data |
| eval c3 | oblique, near band | 16:9 | 84 frames extracted, 30 labelled |
| eval c2 | oblique, far band | 16:9 | 78 frames extracted, 20 labelled |

Frames were sampled at 5 fps (457 from the 4 train videos, then 145 selected for model annotation). After a manual annotation check pilot, I decided to limit manual checks to 60 frames to allocate feasible time (about 2.5 hours) for the task.

Sources and per-clip parameters are described in [DATA.md](DATA.md). Due to the videos' size, originals are kept on [Google Drive](https://drive.google.com/drive/folders/1xkMXsMJ9KEfEa8yYezPjndTGgQ2osa51?usp=sharing), not in the repo.

**Eval clip choice.** The eval clip named in the brief (Pexels 32179597) looks synthetic, shows cars at one constant, close-range size, and has only 6 cars, so it was dropped. Eval c3 was chosen first, but after labelling it had only 6 ground-truth boxes at 200–400 m (42 of 47 far v0 boxes were removed as false positives). Per Rule 4, I added eval c2 (cars ≈ 45–50 px in 4K). This was decided from label coverage, before detector results. Log: [DECISIONS.md](DECISIONS.md).

Following Rule 3, no ready-made aerial datasets were used. The pre-labels (v0) came from a general COCO-pretrained detector (YOLO11x; YOLO11m for c2), which the rule allows. The final 405k-parameter model was trained from scratch.

## 3. Labels

### 3.1 Labelling tool

I used **CVAT Online** (free plan). It works in the browser, so no installation is needed. It imports and exports YOLO 1.1, the format I use for training, and it shows model pre-labels on the frames, so I only fix them. I also looked at Label Studio, but its cloud plan needs an organisation email and the free version needs a terminal install. Free plan: 3 tasks (one training, two eval).

### 3.2 Labelling guideline

Before labelling, I wrote the rules down in [Labeling_Guidelines.md](docs/Labeling_Guidelines.md). The main rules:

| Rule | Decision |
|---|---|
| Classes | One class: `vehicle` (combines car, van, bus, truck). |
| Box size | If a vehicle is visible, it is labelled, even if it is tiny and unclear. |
| Vehicle with a trailer or load (boat, house, crane, lorry) | One box for the whole vehicle with its load. |
| Two-wheelers\* (bicycles, scooters, motorcycles) | Not labelled. |
| Three-wheelers – exception | Three-wheeled vehicles with a covered seat for a passenger: **auto rickshaws and cycle rickshaws** are labelled. |

\* Why motorcycles are not labelled: training clip D has very many of them. Labelling them all would take more time than I had. Rickshaws are the only exception, because they carry a passenger like a small car.

The guideline (final version 1.1) was fixed before I started labelling the eval clips. All decisions are in [DECISIONS.md](DECISIONS.md).

### 3.3 Labelling process

**Step 1: Labels from a model (v0).** Following rule 2, the first labels come from a model. I used a general COCO-pretrained detector, YOLO11x, on tiles of 640 px with 25 % overlap, with a low confidence threshold (0.15), so small cars are not missed. Cars, buses, and trucks were merged into one class, `vehicle`. This raw output is saved as **v0** and is never edited: [labels/v0](labels/v0). (For eval clip c2 I used the smaller YOLO11m, see DECISIONS.md.)

**Step 2: Human-labelling pilot.** I first corrected 20 frames (5 per clip), timed it, and drafted an error taxonomy.

| Clip | Boxes added | Removed | Fixed | Minutes per frame |
|---|---|---|---|---|
| train A | 125 | 1 | 6 | 3.14 |
| train B | 22 | 12 | 15 | 1.97 |
| train C | 7 | 38 | 33 | 1.75 |
| train D | 27 | 74 | 43 | 3.07 |

The model **misses small cars** (clip A: 125 added) and **sees cars that are not there** on busy frames (clip D: 74 removed). The model marked roofs, shadows, road elements, and cyclists as vehicles.

**Step 3: Limiting frames for human correction.** The pilot took about 2.5 minutes per frame on average. Correcting all 145 pre-labelled frames would need about 6 hours, so I limited human correction to **60 frames** (about 2.5 hours): A 13, B 13, C 17, D 17. Only these reviewed frames were used for training. The list is in [reviewed_frames.csv](logs/reviewed_frames.csv).

### Results: what changed after human correction

| Clip | Reviewed frames | Boxes from model (v0) | Boxes after correction (v1) |
|---|---|---|---|
| train A | 13 | 164 | 537 |
| train B | 13 | 157 | 206 |
| train C | 17 | 583 | 456 |
| train D | 17 | 555 | 449 |
| **Total** | **60** | **1,459** | **1,648** |

For the training frames, every fix has a reason code (for example, `small_missed`, `shadow_fp`), saved in [corrections_log.csv](logs/corrections_log.csv). **For the eval clips, I did not log reason codes** (to save time), only the totals.

On the eval c3 clip (30 frames), the model gave 693 boxes, and after my correction, there are 444: 272 unchanged, 96 fixed, **325 removed, 76 added**. It took about 1 hour. Counts for eval c3 come from an automatic comparison of v0 and v1: two boxes are the same object if they overlap by IoU ≥ 0.5 (unchanged if IoU ≥ 0.9, otherwise "fixed"). Boxes only in v0 are "removed"; boxes only in v1 are "added".

For eval c2 clip (20 frames), corrected in CVAT the same way, I did not count the changes.

**What this shows:** the model finds many cars, but about half of its boxes on busy frames were wrong, and it misses small vehicles on the far band. Files: [labels/v1_reviewed](labels/v1_reviewed), [corrections_log.csv](logs/corrections_log.csv).

## 4. Training

### 4.1 Model

I started from the YOLO11 detector and made it thinner, so it fits the limit of 500,000 parameters (rule 5). I reduced the number of channels in every layer (width 0.07 instead of 0.25) and left everything else as it was. A script tried several widths and picked the biggest one under the limit. The standard YOLO11n has 2,590,035 parameters; my model has **405,115** (402,509 after fusing layers). Because the size is custom, it cannot use ready-made pretrained weights, so it was trained from scratch.

### 4.2 Training data and settings

- **Data:** only the 60 frames that I corrected manually.
- **Tiles:** every 4K frame was cut into tiles of 1280 px at the original size, so small cars keep their size.
- **Settings:** 120 rounds (epochs), flips, and scale changes to get more variety out of a few frames. Notebooks ran on Colab (pre-labels, evaluation) and Kaggle (GPU training, because my free Colab GPU quota ran out).
- **Split by time:** the last 20 % of every clip is kept aside for validation (48 frames for training, 12 for validation). These validation frames come from the same videos as the training frames. **They are not the eval clips**, which stay completely separate (rule 1).

### 4.3 Results on validation (not eval)

| Measure | Value | What it means |
|---|---|---|
| Precision | 0.693 | about 69 % of the boxes are real cars |
| Recall | 0.585 | the model finds about 59 % of the real cars |
| mAP50 | 0.643 | overall quality, with boxes counted as correct if they overlap the real box by at least 50 % |
| mAP50-95 | 0.392 | the same, with stricter overlap |

These numbers are for choosing the best training round. They are optimistic because the scenes are the same as in training. Weights: [weights/best.pt](weights/best.pt). Details: [model_info.json](logs/model_info.json).

## 5. Eval setup

### 5.1 How the model was tested

I tested the model on two clips that it never saw during training: **c3** (30 frames) and **c2** (20 frames), with human-corrected labels as the correct answer. The test ran on **Colab** (CPU only).

- **Confidence 0.25:** the model counts a box only if it is at least 25 % sure. I chose this standard value **before I looked at the eval result**, so I could not tune it for a better score.
- **IoU 0.5:** a box is correct if it overlaps my box by at least half.

### 5.2 How far is the car? (distance model)

The task asks for results in two distance bands (0–200 m and 200–400 m), but the videos have no distance metadata. So I estimate it from the **size of the car in the picture**: the smaller the car looks, the farther it is.

> distance = camera focal length × real car length ÷ car length in pixels

Assumptions, all of them guesses:
- **Camera field of view:** 84° (diagonal). Not in the video files; focal length ≈ 2,447 px at 4K.
- **Car length:** 4.5 m for every vehicle.
- **Car length in the picture:** the longer side of the box.

With these assumptions, **200–400 m means a car about 28–55 px long** in a 4K frame. Each box (my label or the model's) is put into a band by its own size. The field of view is a guess; oblique frames make cars look shorter, and vans are longer than 4.5 m, so the bands are a rough sort by car size, not exact distances.

## 6. Results

| Metric | 0–200 m | 200–400 m |
|---|---|---|
| Detection rate (TP / (TP + FN)) | 0.088 | 0.004 |
| Precision (TP / (TP + FP)) | 0.450 | 0.005 |
| False alarms / min (FP × 60 / N_frames)\* | 432 | 1320 |
| Time to first detection (seconds, c3 / c2) | 0.6 / 0.8 | 8.6 / none |
| mAP@0.5 (bonus) | 0.094 | 0.001 |

\* FP per analysed frame × 5 fps × 60; frames are a subsample, so this is an extrapolation.

Ground truth (GT) boxes: 673 (0–200 m) and 238 (200–400 m; 6 from c3, ≈232 from c2).

Time to first detection is limited by the sampling step (0.4–0.8 s). conf 0.25 was fixed before looking at eval; IoU 0.5.

Eval frames with predictions vs ground truth are in [docs/eval_frames/](docs/eval_frames/) (green = GT, red = prediction).

**What the numbers mean**

1. **The pipeline works; the model does not generalise.** The same code finds 59 % of cars (recall 0.589) on 12 held-out frames from the training videos, almost the same as during training (0.585). So the low eval scores are not a code bug.
2. **Likely reasons** (I did not test each one separately):
   - Very little training data: only 48 frames. The model was also trained from scratch.
   - Cars in the near-band eval frames are bigger (median ~130 px) than typical training cars (the largest clip, D, has a median of 120 px).
   - Clip A has many tiny, unclear cars (537 boxes, median 15 px), which shifts the training data towards small objects.
3. **The far band was already weak before eval.** On the validation frames, the model made about 7 false alarms per frame, and on clip B (cars ~35 px) it found only ~17 % of cars. That is the same size range as the 200–400 m band.
4. **No tuning on eval (rule 1):** these numbers are the first and only eval run.

## 7. What I would do next

1. Validate labeling approach (object types and min size) with Product manager and ML engineers to match real-life use cases.
2. Label more scene types (oblique, different altitudes, day/night/twilight): at least 300 reviewed frames, with a second DQA reviewer checking 10 %.
3. Fine-tune a small pretrained detector instead of training from scratch, with a far-band training subset.

## 8.AI use

I used the Claude AI assistant throughout the task as a brainstorming partner and guide through the unknown elements; it wrote the notebooks and helped draft documents. I did the manual labelling, ran the notebooks, finalised the documents, and approved every suggested option.

## 9. Deliverables (GitHub repo)

- **Code:** [src](https://github.com/Svitlana-Khudolii/dataset-pm-test-task/tree/main/src) (frame extraction, manifest) and [notebooks](https://github.com/Svitlana-Khudolii/dataset-pm-test-task/tree/main/notebooks) (v0 pre-labels, training, evaluation)
- **README:** [README.md](README.md) (metrics table in section 6; table also in [logs/metrics_by_band.csv](logs/metrics_by_band.csv))
- **Eval frames, predictions vs ground truth:** [docs/eval_frames/](docs/eval_frames/)
- **Demo video on the eval clip:** [demo] (https://drive.google.com/file/d/1jWPwsZVyvsTNobJ9lgEq8fjGYd9LUfE7/view?usp=drive_link) (ground truth vs prediction, eval clip c3, 30 labelled frames)
- **Weights:** [weights/best.pt](weights/best.pt), model details in [logs/model_info.json](logs/model_info.json)
  

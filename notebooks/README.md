# notebooks/
Run order (Colab for 01–04 and 06, Kaggle GPU for 05):

1. `01_v0_prelabels_cvat.ipynb` – v0 pre-labels for training frames (YOLO11x + SAHI, COCO weights).
2. `02_eval_prelabels_c3.ipynb` – v0 pre-labels for eval clip c3.
3. `03_eval_prelabels_c2_cpu.ipynb` – v0 pre-labels for eval clip c2 (YOLO11m, CPU).
4. `04_split_v1_reviewed.ipynb` – keeps only the reviewed frames (v1_reviewed).
5. `05_train_detector_kaggle.ipynb` – trains the 405k-parameter detector from scratch.
6. `06_eval_metrics.ipynb` – eval metrics by distance band (run once, conf 0.25, IoU 0.5).
7. `07_demo_video.ipynb` – demo video: human ground truth (left) vs model prediction (right) on the 30 labelled eval frames of clip c3 (conf 0.25, same settings as the eval).

Human correction between steps 1–3 and 4 was done in CVAT.

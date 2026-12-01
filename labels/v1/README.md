# v1 labels

v0 corrected manually in CVAT (rule 2: labels start from a model, then are corrected). Exported as YOLO 1.1.

The export contains all 145 selected frames, but only the frames I reviewed and corrected are valid ground truth. They are listed in `logs/reviewed_frames.csv`. Frames that were not reviewed still contain raw v0 boxes and are not used for training.

Source of v0: `labels/v0/`. Correction log: `logs/corrections_log.csv`.

# Aerial vehicle detection: dataset-pm-test-task

Work in progress. Final README (max 4 pages) will follow the structure: Data, Labels, Training, Eval setup, Results, What next.

In a 20-frame pilot (5 frames per clip), I added 181 boxes, removed 125, and adjusted 97 (from corrections_log_pilot.csv). The model's errors depend on the scene: on the high-altitude clip, it mostly missed small vehicles, while on the dense clips, it mostly produced false positives and loose boxes.

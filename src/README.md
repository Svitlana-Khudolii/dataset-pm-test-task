# src/
Small helper scripts for data preparation.

- `extract_frames.sh` – cuts clips A–D into frames at 5 fps (ffmpeg).
- `make_manifest.py` – removes near-duplicate frames (perceptual hash, threshold 6) and writes `data/manifest.csv` with a time-based train/val split (last 20 % of each clip = val).

These were re-written for the repository from the documented parameters; `data/manifest.csv` in the repo is the original output used in the project.
The model code (training, evaluation) lives in `notebooks/`.

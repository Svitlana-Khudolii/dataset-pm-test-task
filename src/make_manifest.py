"""Build data/manifest.csv from frames/<clip>/*.jpg.
Drops near-duplicate neighbouring frames (perceptual hash distance <= HASH_THRESHOLD)
and marks the last 20 % (in time) of each clip as validation.
Needs: pillow, imagehash.  Usage: python src/make_manifest.py
"""
import csv, glob, os
from PIL import Image
import imagehash

FPS = 5
HASH_THRESHOLD = 6
VAL_FRACTION = 0.2
rows = []
for clip in "ABCD":
    files = sorted(glob.glob(f"frames/{clip}/*.jpg"))
    kept, last = [], None
    for f in files:
        h = imagehash.phash(Image.open(f))
        if last is None or (h - last) > HASH_THRESHOLD:
            kept.append(f); last = h
    n_val = round(len(kept) * VAL_FRACTION)
    for i, f in enumerate(kept):
        rows.append({"clip": clip, "frame": os.path.basename(f),
                     "time_s": round(files.index(f) / FPS, 2),
                     "split": "val" if i >= len(kept) - n_val else "train"})
os.makedirs("data", exist_ok=True)
with open("data/manifest.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["clip", "frame", "time_s", "split"])
    w.writeheader(); w.writerows(rows)
print(len(rows), "frames written")

# DATA 

## 1. Data sources

| # | Role | Scene | Pexels link | Downloaded | License |
|---|---|---|---|---|---|
| 1 | train A | highway interchange | pexels.com/video/8968356 | 2026-11-30 | Pexels License |
| 2 | train B | rural highway, light traffic | pexels.com/video/5382494 | 2026-11-30 | Pexels License |
| 3 | train C | simple highway, top-down | pexels.com/video/8457857 | 2026-11-30 | Pexels License |
| 4 | train D | urban intersection | pexels.com/video/3405804 | 2026-11-30 | Pexels License |
| 5 | eval | city highway, daytime | pexels.com/video/32179597 | TBA | Pexels License |

**Note:** the original video clips are stored locally on the author's laptop (`data/raw/`) and are not included in this repository because of their size (up to about 93 MB per clip; GitHub rejects files over 100 MB). They can be re-downloaded from the Pexels links above. The folder is excluded via `.gitignore`.

## 2. Video parameters

| # | Role | Angle | Resolution (px) | Aspect ratio | Original FPS | Video duration (s) | FPS extracted |
|---|---|---|---|---|---|---|---|
| 1 | train A | oblique | 1920x1080 | 16:9 | 29.97 | 19.2 | 96 |
| 2 | train B | oblique | 3840x2160 | 16:9 | 24 | 31.25 | 156 |
| 3 | train C | top-down? | 3840x2160 | 16:9 | 23.98 | 16.9 | 83 |
| 4 | train D | top-down | 3840x2160 | 16:9 | 29.97 | 24.5 | 122 |
| 5 | eval | top-down | TBA | TBA | TBA | TBA | TBA |

**Resolution**, original FPS, and duration were read with `ffprobe` (part of ffmpeg) using scripts written with Claude.
**Aspect ratio** is width divided by height.
**FPS etracted** are the number of JPEG files that `src/extract_frames.sh` (`ffmpeg -vf fps=5`) produced per clip.

**Sampling rate: 5 frames per second** for all training clips, using `ffmpeg` with the filter `-vf fps=5` and JPEG quality `-q:v 2`, run by the script `src/extract_frames.sh` (the rate is set in one place: `FPS=5`). The `fps` filter resamples every clip to 5 fps regardless of its native rate.

## Reviewed frames

The 60 reviewed and corrected training frames (A 13, B 13, C 17, D 17) are stored as images on Google Drive (`output/reviewed_frames/`) and are not in the repository because of their size. Their names are listed in `logs/reviewed_frames.csv`. The remaining 85 selected frames were not reviewed and are not used for training.

Because consecutive native frames are almost identical, they add little new information while multiplying the annotation work. Sampling at 5 fps preserves scene variety while cutting the number of frames to review by roughly 5-6 times, saving annotation time.

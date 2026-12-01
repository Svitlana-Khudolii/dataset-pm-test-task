# DATA 

## 1. Data sources

| # | Role | Scene | Pexels link | Downloaded | License |
|---|---|---|---|---|---|
| 1 | train A | highway interchange | pexels.com/video/8968356 | 2026-11-30 | Pexels License |
| 2 | train B | rural highway, light traffic | pexels.com/video/5382494 | 2026-11-30 | Pexels License |
| 3 | train C | simple highway, top-down | pexels.com/video/8457857 | 2026-11-30 | Pexels License |
| 4 | train D | urban intersection | pexels.com/video/3405804 | 2026-11-30 | Pexels License |
| 5 | eval | city highway, daytime | pexels.com/video/32179597 | 2026-11-30 | Pexels License |
| 6 | eval c3 | intersection, close | pexels.com/video/16808876 | 2026-12-01 | Pexels License |
| 7 | eval c2 | busy street, far objects | pexels.com/video/39463598 | 2026-12-01 | Pexels License |

**Note:** The original video clips are stored locally on the author's laptop (`data/raw/`) and are not included in this repository because of their size (up to about 93 MB per clip; GitHub rejects files over 100 MB). They can be re-downloaded from the Pexels links above. The folder is excluded via `.gitignore`.

## 2. Video parameters

| # | Role | Angle | Resolution (px) | Aspect ratio | Original FPS | Video duration (s) | FPS extracted | Human-reviewed |
|---|---|---|---|---|---|---|---| ---|
| 1 | train A | oblique | 1920x1080 | 16:9 | 29.97 | 19.2 | 96 | 13 |
| 2 | train B | oblique | 3840x2160 | 16:9 | 24 | 31.25 | 156 | 13 |
| 3 | train C | top-down? | 3840x2160 | 16:9 | 23.98 | 16.9 | 83 | 17 |
| 4 | train D | top-down | 3840x2160 | 16:9 | 29.97 | 24.5 | 122 | 17 |
| 5 | eval | top-down | 2160x3840 | 9:16 | 30	| 30.6 | 153 | N/A |
| 6 | eval c3 | oblique, near band | 3840x2160 | 16:9 | 23.98	| 16.7 | 84 | 30 |
| 7 | eval c2 | oblique, far band | 3840x2160 | 16:9 | 23.98	| 15.7	| 78 | 20 |

**Resolution**, original FPS, and duration were read with `ffprobe` (part of ffmpeg) using scripts written with Claude.
**Aspect ratio** is width divided by height.
**FPS etracted** are the number of JPEG files that `src/extract_frames.sh` (`ffmpeg -vf fps=5`) produced per clip.

**Sampling rate: 5 frames per second** for all training clips, using `ffmpeg` with the filter `-vf fps=5` and JPEG quality `-q:v 2`, run by the script `src/extract_frames.sh` (the rate is set in one place: `FPS=5`). The `fps` filter resamples every clip to 5 fps regardless of its native rate.

## 3. Human-reviewed frames

The 60 reviewed and corrected training frames (A 13/40, B 13/25, C 17/40, D 17/40) are stored as images on Google Drive (`output/reviewed_frames/`) and are not in the repository because of their size. Their names are listed in `logs/reviewed_frames.csv`. The remaining 85 selected frames were not reviewed and are not used for training.

Because consecutive native frames are almost identical, they add little new information while multiplying the annotation work. Sampling at 5 fps preserves scene variety while cutting the number of frames to review by roughly 5-6 times, saving annotation time.

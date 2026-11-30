# Decisions log

| Date | Decision | Reason |
|---|---|---|
| 2026-11-30 | The eval clip is used only for the final measurement. Checkpoint, confidence threshold and training length are chosen on training data only. | Rule 1 of the task; prevents tuning on eval results. |

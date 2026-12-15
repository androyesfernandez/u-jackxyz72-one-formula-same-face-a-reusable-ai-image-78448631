# One Formula, Same Face: A Reusable AI Image Recipe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/androyesfernandez/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/androyesfernandez/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

This program writes a compact, reusable image-generation formula that keeps one character's face, style, palette, and lighting identical across scenes by freezing those descriptors verbatim and varying only bracketed slots for pose, wardrobe, setting, and camera. The example character is shown in three scenes, and swapping the frozen face block adapts the same recipe to anyone else. A short verification checklist at the end helps reject generations where the identity has drifted.

## Run

```bash
python3 main.py
```

By default the entry is written to `/output/entry.txt`. Set the `OUTPUT_DIR` environment variable to write `entry.txt` into a different directory instead, for example `OUTPUT_DIR=/tmp/one-formula-test python3 main.py`.

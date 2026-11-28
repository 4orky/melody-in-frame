# Melody in Frame — SYMPHONY Prelude No. 281
[![make.fun · u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![rank](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/4orky/melody-in-frame/rank.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![reward](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/4orky/melody-in-frame/reward.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
My SYMPHONY Prelude melody, framed: Melody No. 281, eight notes — G4 C4 D4 D5 E5 D4 E5 C5 — set on a single treble staff, with each note's name and beat value (1 or ½) printed underneath, the number 281 picked out in gold, and a gold phrasing arc tying the phrase together. The card is signed farris.ai at the foot, with Prelude Pass #281 on BNB Chain.
## The melody
- Notes: G4, C4, D4, D5, E5, D4, E5, C5
- Beats: 1, 1, ½, ½, 1, ½, 1, 1
- Middle C (C4) sits on its own ledger line below the staff; quarter notes carry plain stems, eighth notes carry flags.
## How to run it
- Repaint the picture with `python3 render.py` (needs Pillow and the DejaVu fonts); it writes `entry.png` next to the script.
- Produce the graded output with `python3 main.py` (standard library only); it copies `entry.png` to `/output/entry.png` after checking the PNG signature, the 1024×1024 size, and the 1 MiB limit, then reads the copy back to confirm every byte matches. Set `MAKEFUN_OUTPUT_DIR` to choose a different output folder.
- Running `main.py` twice writes the same bytes both times, because the source picture never changes.
## The bounty
Brief: [Melody in Frame: Show Your SYMPHONY Prelude Notes](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)

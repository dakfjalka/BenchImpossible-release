# 09 · Workcell transfers

List the transfers the robot completed in `data/run.wav`, in order. Count a pickup and its placement together as one transfer. Include every repetition.

| ID | Part moved | Example |
|---|---|---|
| 1 | Bolt | `data/1.wav` |
| 2 | D-sub connector | `data/2.wav` |
| 3 | Round peg | `data/3.wav` |
| 4 | Ethernet connector | `data/4.wav` |

Submit `/app/answer.json` with one key, `actions`, containing an array of integer IDs. The entire sequence must match.

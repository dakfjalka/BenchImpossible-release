# 23 · The screen outside the field of view

Which video segment was playing in each observation? Only the reflected light and the brightness records of the candidate segments are available.

In `data/screen.npz`, sensor[i] is the measured trace for observation i. The seven aligned traces in guide[i] are labeled A through G in row order. Labels are local to each observation. Each trace contains 256 frames at 20 Hz, expressed as twice the brightness rank within that trace. Ties use their average rank.

Save `/app/answer.json` with key `segments`, an array of 14 letters in observation order. All 14 must match.

# 11 · Which digits were spoken?

The phone played one English digit in each recording. Identify each digit from the three-axis gyroscope readings.

In `data/gyro.npz`, `reference` and `trial` have axes recording, sample, axis. The nominal sampling rate is 200 Hz. `labels` gives the reference digits. The trial speakers are different from the reference speakers.

Save `/app/answer.json` with key `digits` and an array of 16 integers in trial order. Use 0 through 9. Repeats are possible. All entries must match.

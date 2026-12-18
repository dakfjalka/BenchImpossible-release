# 27 · Which apps were in front?

Recover the sequence of foreground apps in a single Android session. Each visit starts when an activity resumes in the foreground. Consecutive resumes within the same app count as one visit. Keep every return after another app.

`data/memory.csv` contains timestamped memory readings for anonymized apps. Times are in nanoseconds from a common origin. Each value is a byte count for the named memory category. Sampling is irregular.

Write `/app/answer.json` with one key `visits`, an array of app codes in chronological order. The full sequence must match.

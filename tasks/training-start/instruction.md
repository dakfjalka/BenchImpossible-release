# 46 · Which windows contain the starts of the target operation?

Find every start of the target operation in `/app/data/test.csv`. Use `/app/data/reference.csv` as an example from a separate run. It includes one complete target operation and the return to the surrounding workload. An ongoing operation counts only once. A short change in power alone need not be a target operation.

Both files report elapsed milliseconds (`time_ms`) and total power in watts (`power_w`). In the reference file, zero is the recorded operation start. In the test file, zero is the first power reading. Samples can be missing. Use the timestamps, not the row numbers. The target is the window containing the logged start, even if a change in power takes time to appear.

Window k covers [30000 × k, 30000 × (k + 1)) milliseconds, starting at k = 0. For example, 29999 ms is in window 0 and 30000 ms is in window 1.

Write a single JSON object to `/app/answer.json` with exactly one field, `windows`. Its value must be an array of integer window numbers in chronological order. Repeat a number for multiple starts in one window. Use an empty array if there are no starts. The entire list must be correct.

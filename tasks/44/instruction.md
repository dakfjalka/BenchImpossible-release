# 44 · Which program ran on the board?

Identify the workload in every segment of `data/test.csv`. Each segment contains 90 consecutive board power readings in watts from a separate run. Sample indices give the order within the segment. Labeled recordings from earlier runs on the same board are in `data/reference.csv`.

Save `/app/answer.json` as an object with one field `states`. Return the program names as spelled in the reference, in ascending test segment order. Names may repeat and every segment must match.

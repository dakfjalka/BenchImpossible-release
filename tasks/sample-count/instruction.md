# 34 · How many ratings?

A reporting service produced the same exact mean for each batch of movie ratings. Identify the sample size band of every test batch.

`data/reports.json` gives the inclusive size bands and timings in nanoseconds. Each entry records repeated runs of the same report on one batch on the indicated machine. Calibration and test batches use different movies.

Save `/app/answer.json` with one key `bands`, an array of band labels in test order. Labels may repeat.

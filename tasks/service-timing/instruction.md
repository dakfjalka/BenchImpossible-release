# 54 · Recover the logged class of each timing batch

An adaptive image service logged a class and a request duration. Requests with the same logged class have been grouped into batches. Identify the shared log label of each test batch. The original images and their annotations are unavailable.

In `/app/data/observations.json`, `reference` contains 16 labeled batches of 90 and `test` contains 16 unlabeled batches of 40. Each `seconds` array lists the observed durations in seconds. Each source row is used at most once. Different rows can have equal rounded times. The four log labels are `car`, `horse`, `ship` and `truck`. Labels can repeat. Do not assume particular test counts.

Write one JSON object to `/app/answer.json` containing only `labels`, an array of 16 lowercase labels in test order. All predictions must be correct.

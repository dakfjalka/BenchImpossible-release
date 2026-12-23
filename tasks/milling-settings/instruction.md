# 08 · The missing mill log

`data/job.wav` covers one complete milling job. Each cutting cycle has an outward pass and a return pass at the same settings. `data/examples.csv` labels five single-cycle clips from a different mill running the same type of job.

Recover the spindle speed and feed for every cycle, in order. Both settings use values listed in the examples. Combinations may differ and may repeat.

Return one JSON array of `[rpm, feed_in_min]` pairs, one per cycle. Feed is in inches per minute.

Save your response in `/app/answer.json`.

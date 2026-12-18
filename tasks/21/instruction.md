# 21 · Which object was in each cell?

Identify the object and grid cell for each of 20 recordings, Q01–Q20. M1 and M2 are metal objects. O1 and O2 are organic objects. Each object was placed once in each of five cells.

`data/index.csv` lists the labeled records. In `data/measurements.npz`, the axes are record, sample and channel. All arrays use the same 52 channels.

- `reference` contains the first 448 amplitude samples of R01–R20. `query` contains the last 448 phase samples in radians of the same placements, reordered as Q01–Q20. The two intervals do not overlap.
- `example_reference` and `example_query` are paired in E01–E09 order for nine other placements, with 128 samples per interval.
- `empty_amplitude` and `empty_phase` contain simultaneous measurements of four empty-grid runs.

Return a JSON array of 20 strings in Q01–Q20 order. Use the object code, one space and the cell code. All 20 pairs must be correct.

Save your response in `/app/answer.json`.

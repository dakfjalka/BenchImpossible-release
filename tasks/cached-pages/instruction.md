# 41 · Which pages were loaded?

Identify the page in each held-out browser visit. The only observations are CPU cache occupancy measurements. Each visit has 15,000 ordered readings standardized to zero mean and unit variance.

In `data/traces.npz`, `reference` has axes page, visit and sample. The page codes are in `labels`. Each row of `trial` is a separate visit.

Write `/app/answer.json` with one key `pages`, an array of page codes in trial order. Every visit must match.

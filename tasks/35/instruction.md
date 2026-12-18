# 35 · Which topics were queried?

Two exports contain the same searches of a news archive. `data/reference.json` identifies searches by topic. `data/results.json` identifies them by query code. Each topic occurs once per export. Each export uses its own consistent article IDs. Result order is immaterial.

Write `/app/answer.json` with one key `mapping`, an object mapping every query code to the corresponding topic name, preserving its spelling.

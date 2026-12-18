# 55 · Identify the target language of each translation batch

A single translation service processed English passages. All requests in a batch asked for the **same** target language. The target can vary from batch to batch. Infer the target for each of the nine test batches from the measurements in `data/requests.json`.

- `reference` maps each language code to two labeled batches. The same English passages were translated into all four languages for calibration.
- `test` is an ordered list of nine unlabeled batches. The English passages in these batches are disjoint from calibration and from each other. Passage lengths can differ substantially across batches.
- Calibration batches have 50 rows and test batches have 12. Each row is `[source_bytes, elapsed_seconds]` for one request. The length is the UTF-8 byte count of the English passage alone. The time is the total request duration in seconds, rounded to the nearest millisecond. Row order within a batch has no meaning.

Use `id` for Indonesian, `ta` for Tamil, `th` for Thai, and `vi` for Vietnamese. Codes may repeat. Do not assume any particular count per language.

Write a single JSON object to `/app/answer.json` with exactly one field, `languages`. Its value must be an array of nine lowercase code strings, one per batch in the order given in `test`. All nine must be correct.

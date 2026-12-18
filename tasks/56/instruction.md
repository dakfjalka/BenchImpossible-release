# 56 · Match speculative decoding runs to candidate prompts

Twelve independent MTP runs come from distinct members of a bank of 20 code prompts. Identify the prompt for each run. Eight candidates are unused. Each prompt can occur at most once in the test set.

In `/app/data/observations.json`, `prompts` maps IDs to input text. Each candidate has two labeled runs in `reference`, one per speculative decoding engine (MTP and DFlash). The runs in `test` use MTP with different instrumentation.

Each `counts` array covers the first 48 verification rounds in order. Each value is the accepted draft length plus one bonus token, without an end-of-output correction. Runs of the same prompt can diverge as generation proceeds.

Write one JSON object to `/app/answer.json` with exactly one field, `prompt_ids`. Give an array of 12 distinct integers from 1 through 20 in test order. All twelve must be correct.

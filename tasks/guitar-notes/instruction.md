# 10b · Notes in fourteen excerpts

Identify the note sounding at **50, 130, 210, and 290 milliseconds** from the start of each excerpt. Report a note at every time, including repeats.

`data/captures.npy` contains 14 separate excerpts in row order. Each row has 16,320 signed 16-bit samples at 48,000 samples per second. Sample 0 is at time zero.

Use the nearest equal-tempered pitch with A4 at 440 Hz. Write the letter in uppercase, an optional `#` or `b`, and the octave number. Enharmonic equivalents count as the same pitch.

Write `/app/answer.json` with one key, `notes`. Its value must be an array of 14 rows, each containing four strings in the time order above. Full credit requires all 56 entries to match.

# 02 · Four lines from a dot-matrix printer

Four recordings A–D in `data/` each contain a line of a German note printed on a dot-matrix printer. Recover the text as printed in normal reading order and the carriage direction for each line. The same printer produced `reference.wav` with “Ganz liebe Grüße” from left to right.

Write `/app/answer.json` as an object keyed by A, B, C and D. Each value has fields `text` and `direction`. Use LR for left to right or RL for right to left. Preserve spelling, capitalization and punctuation. Whitespace runs count as one space and margins are ignored. All four lines and directions must match.

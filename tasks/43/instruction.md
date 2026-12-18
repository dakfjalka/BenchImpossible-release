# 43 · A missing layer log

Recover the sequence of operations in a recorded neural network inference run.

`data/probe.csv` is the output of a magnetic induction sensor near the graphics card power lead. The time in milliseconds and sensor voltage were digitized from the measured curve. The execution log and operation boundaries have been removed.

Use the operation codes `conv` (convolution), `bn` (batch normalization), `relu`, `maxpool` and `add`. Write `/app/answer.json` with key `layers`, an array of operation codes in execution order. Include all repetitions. The entire sequence must match.

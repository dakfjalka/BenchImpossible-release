# 52 · Match fixed radio links across days

Six same-model transmitters sent the same preamble on two days without changing positions. Match the transmitter–location pairs across the two days. The recordings include propagation and receiver effects. They cannot establish that an individual radio would be identifiable after moving it.

The files in `/app/data/` are A1.npy through A6.npy for day one and B1.npy through B6.npy for day two. Each array has shape (256, 256, 2), indexed by recording, sample and component (I, Q). All recordings in a file belong to one link on one day.

Write a single JSON object to `/app/answer.json` with exactly one field, `matches`. Give six strings in A1 to A6 order. Use each of B1 through B6 exactly once in the array. The entire answer must be correct.

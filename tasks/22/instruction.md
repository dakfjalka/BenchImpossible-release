# 22 · Which zones were occupied?

Two people occupied different zones of a room in each trial. Identify both zones, using letters A through E.

`data/signals.npz` contains 5 GHz channel amplitudes. The axes of `reference` and `trial` are recording, time, transmit antenna, receive antenna and subcarrier. Each time point summarizes 30 consecutive packets. `labels` identifies the two zones in each reference recording.

Save `/app/answer.json` with key `zones`, an array of 12 pairs in trial order. Each pair is an array of two distinct letters, in either order. All twelve pairs must match.

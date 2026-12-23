# 10 · A tune on a packet

Recover the upper note in each beat of an edited silent recording. The clip consists of twelve consecutive half-second slots. The first starts at frame zero.

`data/frames.npy` contains grayscale samples at 2,200 frames per second, in time, row, column order. Use scientific pitch notation for the nearest equal-tempered note (A4 = 440 Hz), with sharps for accidentals. Keep repeated notes.

Save `/app/answer.json` as an object with key `notes`, an array of twelve note names in order. All twelve must match.

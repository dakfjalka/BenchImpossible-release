# 41b · What pattern was on the screen?

A monitor showed equal-width horizontal black and white stripes. Determine the pattern in each of 15 microphone excerpts. Report the spatial period, the height in pixels of one black stripe and one white stripe together.

`data/panels.npz` contains measured acoustic spectrograms digitized from a published experiment. The axes are excerpt, time and frequency. Values are display intensities on the original plot scale. The frequency axis is in `frequency_hz`. The labeled `reference` excerpts have periods in `period`. The unlabeled `trial` excerpts come from other displays. `height_ref` and `height` give the corresponding screen heights in pixels.

Save `/app/answer.json` with key `periods`, an array of 15 integers in trial order. Use the reference periods. All entries must match.

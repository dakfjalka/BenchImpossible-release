# 29 · Locate the camera

Give the horizontal position and heading of the camera for `data/test.png`.

`data/landmarks.json` contains the camera matrix `K` in pixels, the optical center height `height_m` and the scene coordinates `xyz` of the central point in each reference patch. Patches show a different viewpoint. Scene axes point east, north and up, in meters. The camera axes point right, down and forward. Pitch and roll are unrestricted. The image is distortion-corrected. The center of the top-left pixel is (0, 0).

Save one JSON object to `/app/answer.json` with numeric fields `x_m` (east), `y_m` (north) and `azimuth_deg` (horizontal heading clockwise from north, 0 inclusive to 360 exclusive). Allowable errors are 0.10 m in the horizontal plane and 1° in heading.

# 30 · Where and when were these photographs taken?

Estimate the location, time of day and heading for each of the six photographs in `data/`.

Save `/app/answer.json` as an object with key `views` and six objects in order from view_1.png to view_6.png. Each must contain `lat_deg` and `lon_deg` in decimal degrees, `local_time` as a 24-hour HH:MM string, and `azimuth_deg` clockwise from true north, 0 inclusive to 360 exclusive. Use numbers for the three angles. Latitude is positive north and longitude positive east.

For each view the limits are 1 km great-circle distance, 60 minutes of clock time and 15 degrees of heading. All three conditions must hold for all six views.

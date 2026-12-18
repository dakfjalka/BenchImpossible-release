# 16 · When did the kettle start heating?

List all minutes when the kettle started heating on the test day. A start is the first individual kettle reading at or above 1,800 W following one below 1,800 W. The kettle was off at midnight.

`data/test_aggregate.csv` covers one day. The two `ref_` files cover another day in the same home. The aggregate readings are in VA and individual appliance readings in W. Each meter samples independently about every six seconds. Time is in seconds since midnight UTC.

Save one JSON object to `/app/answer.json` with the field `starts`, an array of 24-hour `HH:MM` strings in chronological order. Drop seconds and report each minute once. Use an empty array for no starts.

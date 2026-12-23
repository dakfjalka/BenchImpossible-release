# 57-single · Which model produced each batch?

`data/reference.json` contains four labeled batches per model. `data/test.json` contains six unlabeled batches. Each batch holds eight responses from one model. A response lists successive streaming intervals in milliseconds.

Identify the model for every test batch. Models may repeat. Save a JSON object to `/app/answer.json` with one field `models`, an array of six model IDs in test order.

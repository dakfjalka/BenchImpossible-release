# 57 · Identify serving endpoints from streaming cadence

Two publicly documented deployments of the same model differ in hardware, configuration and offered load. Identify the deployment that produced each test batch. The labels denote the two deployments as a whole.

Each batch contains six distinct responses from one deployment. The logger recorded 128 consecutive inter-token intervals for each response. Only the order and relative sizes within each response are released. Independently for each response, the intervals were ranked from shortest to longest, breaking ties by arrival order. Ranks 1–8 became code 0, ranks 9–16 code 1, and so on through code 15. The 128 codes are stored in their original temporal order.

`/app/data/reference.json` contains 12 batches labeled P or R in the field `model`. `/app/data/test.json` contains 12 unlabeled batches. Labels may repeat. Do not assume a fixed class count.

Write a single JSON object to `/app/answer.json` containing only the field `models`, an array of 12 strings (P or R) in test order. All assignments must be correct.

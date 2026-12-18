# 47 · GPU decode settings across workloads

Each row comes from a separate inference run on the same GPU type. Two model workloads were measured with the same prefill policy. Each can use any of three decode pauses per step. Identify the pause setting used by each test run.

| Setting ID | Pause |
|---|---|
| 1 | 5 ms |
| 2 | 10 ms |
| 3 | 20 ms |

In `/app/data/observations.json`, the labeled `reference` rows include `setting_id`. Each row gives average board power in watts, total energy in joules, peak memory in MB and the number of tokens generated. Runs can finish early. The two workloads are not named in the logs. The anonymous `group` identifies the input, which may be used with either workload. Reference and test groups are disjoint. Settings may repeat or be absent within a group.

Write only one JSON object to `/app/answer.json`. Its only field, `setting_ids`, must be an array of 15 integers in test order. Every item must be correct.

# BenchImpossible

**Big Agent is Watching You**
*An Empirical Study of Things That Should Probably Not Work*

Can a coding agent read a word from the motion of a pen, recover a melody from a silent video, or recognize a model deployment from the timing of its replies? BenchImpossible tests whether an agent can devise and implement its own analysis when given recorded observations and a question.

[Browse the 60 tasks](TASKS.md) · [Pen motion](tasks/01/instruction.md) · [Music from video](tasks/10/instruction.md) · [Token timing](tasks/57/instruction.md)

## Repository contents

This source release contains the task prompts, resource limits, environment definitions and grading code. Running the full benchmark requires a separate input package and a reviewer-held set of answer keys.

| Path within a task | Purpose |
|---|---|
| `instruction.md` | Question and required answer format |
| `task.toml` | Agent, environment and verifier settings |
| `environment/Dockerfile` | Runtime dependencies and input layout |
| `tests/` | Grading scripts and task-specific rules |

## Evaluation

Each attempt starts in a fresh workspace. The agent gets the prompt and input files, then has 900 seconds to write its answer. A separate verifier checks the complete submission. Each task is run three times on the same inputs.

| Metric | Calculation |
|---|---|
| Avg@3 | Successful attempts divided by 180 |
| Pass@3 | Tasks solved at least once divided by 60 |
| Pass³ | Tasks solved on all three attempts divided by 60 |

Place each task's input files under `environment/data/` before building the image. Keep grading files and answer keys outside the agent's workspace. With the corresponding key at `tests/answer.json`, a reviewer can grade a submission from the repository root.

```sh
sh tasks/01/tests/test.sh /path/to/submission.json /path/to/reward.txt
```

The verifier writes 1 for a pass and 0 for a failed submission.

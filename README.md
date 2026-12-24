# BenchImpossible

English | [简体中文](README_cn.md)

[![arXiv](https://img.shields.io/badge/arXiv-2612.39025-b31b1b.svg)](https://arxiv.org/abs/2612.39025)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Big Agent is Watching You**
*An Empirical Study of Things That Should Probably Not Work*

Can a coding agent read a word from the motion of a pen, recover a melody from a silent video, or recognize a model deployment from the timing of its replies? BenchImpossible tests whether an agent can devise and implement its own analysis when given recorded observations and a question.

[Paper (arXiv)](https://arxiv.org/abs/2612.39025) · [Browse the 60 tasks](TASKS.md) · [Pen motion](tasks/pen-motion/instruction.md) · [Music from video](tasks/music-from-video/instruction.md) · [Deployments](tasks/deployments/instruction.md)

![Avg@3 across 15 agent configurations, led by GPT-6.3 Astra at 77.2%, and the 60 tasks grouped by setting](assets/leaderboard.png)

## Task distribution

What do [90 seconds of network traffic](tasks/video-id/instruction.md) and [16 seconds of 3D printer audio](tasks/3d-printer-position/instruction.md) have in common? Both tasks test reference matching. The agent compares a short clip with longer recordings to identify a video in one case and a printer program and time offset in the other.

The chart groups tasks by evidence type (left) and primary capability (right). The five columns cover cue selection, signal extraction, reference matching, cross-condition transfer and joint constraint solving.

![Task distribution across five settings, with 31 physical measurements, 23 logical traces and 6 other sources of evidence. Reference matching is the most common primary capability, with 15 tasks.](assets/composition.png)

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
sh tasks/pen-motion/tests/test.sh /path/to/submission.json /path/to/reward.txt
```

The verifier writes 1 for a pass and 0 for a failed submission.

## Citation

If you find BenchImpossible useful in your work, please cite our paper:

```bibtex
@misc{xia2026bigagentwatchingyou,
  title         = {Big Agent is Watching You: An Empirical Study of Things That Should Probably Not Work},
  author        = {Xilin Xia and Qianzhen Chen and Tianfu Wang and Zhezheng Hao and Ziyan Liu and Lixin Liu and Heying Chen and Yiyang Lu and Haochen Luo and Zishen Meng and Hongyuan Zhu and Liyi Chen},
  year          = {2026},
  eprint        = {2612.39025},
  archivePrefix = {arXiv},
  url           = {https://arxiv.org/abs/2612.39025}
}
```

## License

The original code and task definitions are available under the [MIT License](LICENSE). External datasets retain their own licenses.

The leaderboard uses [LobeHub Icons](https://github.com/lobehub/lobe-icons) under the [MIT License](assets/LobeHub-LICENSE.txt). Model and provider logos belong to their respective owners.

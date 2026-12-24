# BenchImpossible

[English](README.md) | 简体中文

[![arXiv](https://img.shields.io/badge/arXiv-2612.39025-b31b1b.svg)](https://arxiv.org/abs/2612.39025)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Big Agent is Watching You**
*An Empirical Study of Things That Should Probably Not Work*

通用编程智能体能否从笔迹运动中读出文字、从无声视频里还原旋律，或者通过回复节奏识别背后的模型部署？BenchImpossible 用来检验一个问题：当只提供记录好的观测数据和明确目标时，智能体能否独立设计并实现自己的分析方法。

[论文 (arXiv)](https://arxiv.org/abs/2612.39025) · [浏览全部 60 道任务](TASKS.md) · [笔迹运动](tasks/pen-motion/instruction.md) · [无声视频听歌](tasks/music-from-video/instruction.md) · [模型部署识别](tasks/deployments/instruction.md)

![15 个智能体配置在 60 道任务上的 Avg@3 成绩（GPT-6.3 Astra 以 77.2% 居首）及按场景划分的任务分布](assets/leaderboard.png)

## 任务分布

[90 秒加密网络流量](tasks/video-id/instruction.md)和 [16 秒 3D 打印机音频](tasks/3d-printer-position/instruction.md)有什么共同点？这两道任务考察的都是**参考匹配**：智能体需要将较短的片段与更长的参考记录进行比对，分别识别出正在播放的视频，以及打印机所运行的程序与时间偏移。

下图从证据类型（左）与核心能力（右）两个维度对 60 道任务进行了分组。右侧五列依次对应：线索筛选、信号提取、参考匹配、跨条件迁移以及联合约束求解。

![按五大场景划分的任务分布：包含 31 道物理测量、23 道数字痕迹和 6 道其他证据来源。参考匹配是最常见的主要能力，共 15 道任务。](assets/composition.png)

## 仓库内容

本源码发布包包含全部任务的题面说明、资源限制、运行环境定义以及自动判分代码。运行完整基准测试还需要单独的输入数据包，以及由评审方保管的标准答案集。

| 任务内路径 | 用途 |
|---|---|
| `instruction.md` | 任务问题描述与要求的作答格式 |
| `task.toml` | 智能体、运行环境与验证器配置 |
| `environment/Dockerfile` | 运行时依赖与输入文件目录结构 |
| `tests/` | 自动判分脚本与各任务专用规则 |

## 评测方式

每次尝试都在全新的独立工作区中启动。智能体获得题面和输入文件后，有 900 秒时间生成最终答案，随后由独立的验证器对完整提交进行检查。每道任务在相同输入上重复运行三次。

| 指标 | 计算方式 |
|---|---|
| Avg@3 | 通过的尝试总次数 ÷ 180 |
| Pass@3 | 至少通过一次的任务数 ÷ 60 |
| Pass³ | 三次尝试全部通过的任务数 ÷ 60 |

构建镜像前，请将各任务的输入文件放入 `environment/data/`，同时将判分脚本与标准答案保存在智能体工作区之外。在 `tests/answer.json` 放置对应答案后，评审方即可在仓库根目录运行判分脚本：

```sh
sh tasks/pen-motion/tests/test.sh /path/to/submission.json /path/to/reward.txt
```

验证器会在结果文件中写入 `1`（通过）或 `0`（未通过）。

## 引用

如果 BenchImpossible 对你的研究或工作有帮助，欢迎引用我们的论文：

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

## 许可协议

本仓库的原创代码与任务定义采用 [MIT License](LICENSE) 开源；引用的外部数据集保留其原有许可协议。

排行榜图表使用了基于 [MIT License](assets/LobeHub-LICENSE.txt) 的 [LobeHub Icons](https://github.com/lobehub/lobe-icons)。各模型与厂商徽标的权利归其各自所有者所有。

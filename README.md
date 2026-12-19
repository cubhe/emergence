# emergence：神经网络生长过程中的表征发育与分化

本项目研究：对已经训练过的 Transformer 做保函数扩容（把 FFN 神经元一分为二，或加入输出权重为零的新神经元）之后，新增的自由度在继续训练中变成了什么；分化出的神经元是否带来新的功能，是否在独立训练的模型之间重复出现。
本仓库只放代码与文档，供项目成员与执行 agent 使用；数据、检查点与日志放在 scratch。

## 状态（2026-12-18）

- 只有计划（PLAN.md 草案 v2）与两份独立评审（Claude、Gemini Carbon），没有代码、数据或训练结果。
- Phase 0a（零训练：在公开的 Pythia / PolyPythias 检查点上追踪 Rosetta Neurons）第 1 项已完成，结果见 `docs/results/p0a_turnover.md` 与 `docs/PLAN.md` 第 2 节。
- H100 尚未申请。

## 先读

1. `docs/PLAN.md`：唯一的计划与进度来源（阶段、实验组、预登记判据、待用户决定的事项、进度记录）。
2. `docs/proposal_v0.md`：原始提案存档，不修改。
   `docs/background.md`：理论脉络（光场几何涌现、Barlow 2001 的"使隐性冗余显性化"）与本项目的对应。
   `docs/notion/`：Notion「SMT / 涌现」的导出，含 113 篇相关论文的解读、讨论与笔记（入口 `docs/notion/papers/README.md`，说明见 `docs/notion/EXPORT.md`）。
3. `docs/reviews/`：独立评审，每次一个文件，按日期命名。
4. `AGENTS.md`：给 agent 的工作规则。

## 目录

```text
docs/
  PLAN.md            计划与进度
  proposal_v0.md     原始提案（存档）
  background.md      理论脉络与先前讨论
  reviews/           评审意见
  results/           由脚本生成的结果表（不手写）
  notion/            Notion「SMT / 涌现」导出：papers/（113 篇论文解读，A–G 七组）、discussions/、notes/
src/emergence/       库代码（neuron_stats.py：激活捕获、流式矩、全对全相关、互为最近邻）
scripts/             入口脚本与 slurm/ 作业脚本（export_notion.py：从 Notion 重新导出 docs/notion/）
tests/               单元测试
configs/             实验配置（需要时再建）
```

大文件一律放 `/global/scratch/users/cubhe/emergence/`：

```text
data/      分词后的语料、固定探针语料
runs/      检查点与训练日志，每个 run 一个子目录
logs/      Slurm 标准输出与标准错误
reviews/   评审的原始记录（prompt、stream-json 输出、权限策略文件）
```

## 环境

- Python：Phase 0a 用 `/global/scratch/users/cubhe/conda_envs/jsmt/bin/python`（Python 3.11.16，torch 2.10.0+cu128，transformers 5.18.0），只读复用。
  单元测试：`cd /global/home/users/cubhe/emergence && /global/scratch/users/cubhe/conda_envs/jsmt/bin/python -m pytest -q tests`。
- GPU：H100 / H200 在 es2 分区（每节点 8 卡、112 CPU 核），账户 `pc_alsrixs`，QOS `es2_normal` 单作业上限 3 天。
  A40 / A100 在 es1，适合 Phase 0 与小规模试点。空闲情况用 `/global/home/users/cubhe/check_idle_gpu_cluster.sh` 查询。

## 已知限制

- 提案中引用的 Rosetta Neurons 数据表（arXiv:2606.03990，Table 4）尚未对照原文核实。
- 提案中的吞吐假设（语言模型 100–250 TFLOP/s/卡）尚未实测。
- 提案附带的预算表 `h100-research-budget.xlsx` 在用户本机，本仓库中没有副本；预算数字已在 `docs/reviews/2026-12-18_claude.md` 中独立复算。

# emergence agent 规则

- 动手前先读 `docs/PLAN.md`。判据先在 PLAN.md 登记再跑实验；跑完不改阈值；判定结果写回 PLAN.md。
- `docs/proposal_v0.md` 是存档，不修改。计划的改动只写进 PLAN.md，并在其"进度记录"里注明日期与原因。
- 评审：每个计划或重大决定先交独立只读评审，向用户转述评审意见与采纳情况。2026-12-18 用户指定的评审人是 agy 的 Gemini Carbon；调用方式与只读权限策略见 `/global/scratch/users/cubhe/emergence/reviews/2026-12-18_carbon/`（`run_carbon.sh`、`carbon_review_policy.json`）。评审结论存入 `docs/reviews/<日期>_<评审人>.md`。
- Python：Phase 0a 用 `/global/scratch/users/cubhe/conda_envs/jsmt/bin/python`（只读复用 jsmt 的环境：torch 2.10.0+cu128、transformers 5.18.0；不在其中安装任何东西）。训练阶段的环境另定。新增依赖需用户批准。
- 集群：账户 `pc_alsrixs`；作业名前缀 `emg_`；不碰别人的作业。es2（H100 / H200）单作业 ≤3 天，训练必须支持断点续跑。agy 不提交 Slurm 作业，长任务由主会话提交。
- 大文件只写 `/global/scratch/users/cubhe/emergence/`。不保存全量激活：分析用流式累积量（见 PLAN.md 的度量一节）。
- 下载（数据集、分词器、Pythia / PolyPythias 检查点）须用户逐项批准。
- 报告中的每个数字由脚本从结果 JSON 生成，不手写。
- 不打印、不复制任何凭据。

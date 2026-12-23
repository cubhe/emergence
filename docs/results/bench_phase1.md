# Phase 1 吞吐实测（计时，不训练、不判定）

由 `scripts/bench_phase1.py` 从 `/global/scratch/users/cubhe/emergence/runs/bench_phase1_20261223_h100_det/synthetic/result.json` 生成。GPU：NVIDIA H100 80GB HBM3（n0069.es2）；数据：synthetic；确定性算子（train.py --deterministic）；每步 64 个序列 × 1024 个预测目标；每个配置先跑 5 步不计时，再计时 20 步，取每步时间的中位数。git f14e51ddab45（工作树有改动），计时脚本 sha256 782c2e39bb8a。

| 配置 | FFN 块 | 参数量 | 微批 | 每步秒数（中位数） | 每秒预测目标 | 峰值显存 GiB |
|---|---|---:|---:|---:|---:|---:|
| narrow | 4096 | 253.05M | 16 | 0.4747 | 138,058 | 25.7 |
| narrow | 4096 | 253.05M | 32 | 0.4511 | 145,265 | 47.0 |
| wide | 8192 | 387.34M | 16 | 0.5720 | 114,566 | 31.9 |
| wide | 8192 | 387.34M | 32 | 0.5449 | 120,268 | 57.3 |
| wide2 | 4096+4096 | 387.34M | 16 | 0.5807 | 112,865 | 31.9 |
| wide2 | 4096+4096 | 387.34M | 32 | 0.5510 | 118,951 | 57.3 |

各配置取最快的微批：narrow 145,265 目标/秒（微批 32）；wide 120,268 目标/秒（微批 32）；wide2 118,951 目标/秒（微批 32）。

按实测速率折算的方案 S 训练卡时（3 个种子；单卡、现有代码、无 torch.compile；不含评估、检查点与分析）：

| 方案 | 每组总长 | 扩容点 | 卡时 | 加 E′ 后 | E′ 增量 |
|---|---:|---:|---:|---:|---:|
| 10B（登记） | 10.00B | 3.00B | 224 | 273 | 49 |
| 9.8B，扩容点仍在 3B | 9.80B | 3.00B | 219 | 267 | 48 |
| 9.8B，扩容点按比例 | 9.80B | 2.94B | 220 | 268 | 48 |

这些卡时是在 NVIDIA H100 80GB HBM3 上测得；不是 H100 时不能直接当作 H100 卡时。

对照（real 数据，确定性算子，NVIDIA H100 80GB HBM3，/global/scratch/users/cubhe/emergence/runs/bench_phase1_20261223_h100_det/real/result.json）：narrow 微批 16 每步 0.4731 秒、138,525 目标/秒；本报告主表为 0.4747 秒、138,058 目标/秒。

对照（real 数据，确定性算子，NVIDIA H100 80GB HBM3，/global/scratch/users/cubhe/emergence/runs/bench_phase1_20261223_h100_det/real/result.json）：narrow 微批 32 每步 0.4507 秒、145,411 目标/秒；本报告主表为 0.4511 秒、145,265 目标/秒。

对照（synthetic 数据，未开确定性算子，NVIDIA H100 80GB HBM3，/global/scratch/users/cubhe/emergence/runs/bench_phase1_20261223_h100/synthetic/result.json）：narrow 微批 16 每步 0.4372 秒、149,901 目标/秒；本报告主表为 0.4747 秒、138,058 目标/秒。

对照（synthetic 数据，未开确定性算子，NVIDIA H100 80GB HBM3，/global/scratch/users/cubhe/emergence/runs/bench_phase1_20261223_h100/synthetic/result.json）：narrow 微批 32 每步 0.4199 秒、156,093 目标/秒；本报告主表为 0.4511 秒、145,265 目标/秒。

对照（synthetic 数据，未开确定性算子，NVIDIA H100 80GB HBM3，/global/scratch/users/cubhe/emergence/runs/bench_phase1_20261223_h100/synthetic/result.json）：narrow 微批 64 显存不足。

对照（synthetic 数据，未开确定性算子，NVIDIA H100 80GB HBM3，/global/scratch/users/cubhe/emergence/runs/bench_phase1_20261223_h100/synthetic/result.json）：wide 微批 16 每步 0.5330 秒、122,954 目标/秒；本报告主表为 0.5720 秒、114,566 目标/秒。

对照（synthetic 数据，未开确定性算子，NVIDIA H100 80GB HBM3，/global/scratch/users/cubhe/emergence/runs/bench_phase1_20261223_h100/synthetic/result.json）：wide 微批 32 每步 0.5138 秒、127,555 目标/秒；本报告主表为 0.5449 秒、120,268 目标/秒。

对照（synthetic 数据，未开确定性算子，NVIDIA H100 80GB HBM3，/global/scratch/users/cubhe/emergence/runs/bench_phase1_20261223_h100/synthetic/result.json）：wide 微批 64 显存不足。

对照（synthetic 数据，未开确定性算子，NVIDIA H100 80GB HBM3，/global/scratch/users/cubhe/emergence/runs/bench_phase1_20261223_h100/synthetic/result.json）：wide2 微批 16 每步 0.5416 秒、121,009 目标/秒；本报告主表为 0.5807 秒、112,865 目标/秒。

对照（synthetic 数据，未开确定性算子，NVIDIA H100 80GB HBM3，/global/scratch/users/cubhe/emergence/runs/bench_phase1_20261223_h100/synthetic/result.json）：wide2 微批 32 每步 0.5206 秒、125,893 目标/秒；本报告主表为 0.5510 秒、118,951 目标/秒。

对照（synthetic 数据，未开确定性算子，NVIDIA H100 80GB HBM3，/global/scratch/users/cubhe/emergence/runs/bench_phase1_20261223_h100/synthetic/result.json）：wide2 微批 64 显存不足。

对照（real 数据，未开确定性算子，NVIDIA H100 80GB HBM3，/global/scratch/users/cubhe/emergence/runs/bench_phase1_20261223_h100/real/result.json）：narrow 微批 32 每步 0.4191 秒、156,384 目标/秒；本报告主表为 0.4511 秒、145,265 目标/秒。

计时只覆盖训练步本身；所有配置的损失都为有限值：是。

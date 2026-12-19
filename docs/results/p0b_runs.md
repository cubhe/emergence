# Phase 0b：GPU 检查与学习率选择

由 `scripts/report_p0b_runs.py` 从 `/global/scratch/users/cubhe/emergence/runs/p0b` 生成。

## GPU 检查

GPU：NVIDIA A40

| 检查 | 结果 |
|---|---|
| B_equals_uninterrupted_bitwise | True |
| split_resume_bitwise | True |
| split_rerun_bitwise | True |

函数保持误差（logits，分裂或扩容前后之差）：

| 情形 | max abs | mean abs |
|---|---|---|
| split_perp_0.05_fp32 | 3.34e-06 | 2.54e-07 |
| split_perp_0.05_bf16 | 0.0312 | 0.00137 |
| split_eps0_fp32 | 2.86e-06 | 1.82e-07 |
| split_eps0_bf16 | 0.0312 | 0.00105 |
| expand_fp32 | 0 | 0 |
| expand_bf16 | 0 | 0 |

计时（修数据读取之前，批 64）：底座 2.18 s/step，分裂后 0.65 s/step（后者读的多为已缓存数据）。

## 峰值学习率选择

规则：第 1000 步评价损失最低者（评价流前 64 批）。

| 学习率 | eval 损失 @500 | eval 损失 @1000 | 末步训练损失 | 被裁剪的记录比例 | s/step（中位） |
|---|---|---|---|---|---|
| 0.0005 | 5.2609 | 4.5668 | 4.5758 | 0.20 | 0.610 |
| 0.001 | 4.9931 | 4.4041 | 4.4265 | 0.05 | 0.610 |
| 0.002 | 4.7724 | 4.3605 | 4.3845 | 0.05 | 0.602 |

选定：0.002

# FineWeb-Edu sample/10BT 的 GPT-NeoX 分词结果（2a）

由 scripts/report_p0b_data.py 从 totals.json 生成。按文档 id 的 blake2b 哈希分组：千分位 < 5 为评价集，5–6 为探针集，其余为训练集。训练集与评价集的每个文档后加 end-of-text（id 0），token 数含之；探针集不加。

| 集合 | 文档数 | NeoX token 数 | GPT-2 token 数（数据卡） | NeoX / GPT-2（去掉 end-of-text） |
|---|---:|---:|---:|---:|
| train | 9,604,882 | 9,850,576,857 | 9,903,657,482 | 0.9937 |
| eval | 47,764 | 48,994,881 | 49,264,176 | 0.9936 |
| probe | 19,455 | 19,865,198 | 19,996,519 | 0.9934 |

FineWeb-Edu 探针：15,676 行，10,000,645 个 token（探针集文档按第二个哈希排序，每个取前 1024 个 token，短文档保留）。
训练集共 9.851B token；方案 S 的 C 组需 10B token 单遍，差 0.149B。

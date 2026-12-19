# 关于 docs/notion/

这里是 Notion「SMT / 涌现」页面树的 Markdown 导出（2026-12-19 同步，146 页），由 `scripts/export_notion.py` 通过 Notion REST API 生成。不要直接手改这些文件；Notion 是源头，改完重新导出。

## 结构

| 路径 | Notion 来源 |
|---|---|
| `README.md` | SMT / 涌现（根页） |
| `papers/README.md` | 涌现相关论文 113 篇｜解读与中英对照（总目录、阅读路线、未解决问题） |
| `papers/A-…` ～ `papers/G-…` | 7 个主题页，每篇论文一个文件，文件名以编号开头（A01、D04 …） |
| `discussions/` | 讨论 01（隐式表征如何涌现）、讨论 02（光场、几何与 3DGS）及其子页，《From Redundancy to Emergence》专题 |
| `notes/` | 根页下的其他笔记：完整对话、world model 随想、3DGS 共享物理表征、从预测到抽象等；`notes/尝试01-Rosetta-Neurons/` 含主页与两个子页（01 Rosetta 神经元精读、02 当神经元翻倍） |

每个文件开头有指向 Notion 原页的链接。页面之间的链接已改成相对路径。

## 没有导出的内容

- **附件**：Notion 页里挂的 PDF（中英对照 PDF、英文原文）、HTML 阅读版和图片没有放进仓库（Notion 托管文件的临时签名链接一律替换为占位），正文里用 📎 占位标出文件名。PDF 的本地副本在 `../SMT-emergence-papers/`。
- A18、D07、D18、D19、G07、G08、G09、G18、G21 这 9 页包含英文原文全文和逐段译文，引用或转载前注意各篇原文的许可。

## 重新导出

```bash
python3 scripts/export_notion.py 43851f3253a98190b6a5ed91f99795b9 docs/notion --refresh
```

需要 `~/.claude/skills/notion-write/.env` 中的 `NOTION_API_KEY`，且该 integration 已被邀请到「SMT / 涌现」页。只用 Python 标准库。原始块缓存写在 `docs/.notion_cache.json`（已在 .gitignore 中）。

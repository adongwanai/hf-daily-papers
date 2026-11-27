---
name: adong-daily-paper
description: 阿东的 HuggingFace 每日论文账本与站点更新 Skill。抓取 HF Daily Papers，生成去套话的结构化中文要点，同步输出干净的 Markdown 归档文档并更新静态网页（支持一键推送 GitHub Pages）。当用户要求「HF 今日论文」「跑一份 HF 日报」「更新论文站」「adong-daily-paper」或总结某日 HF papers 页面时触发。
---

# Adong Daily Paper (Markdown + Static Ledger)

## 目录约定

先定位仓库根目录 `REPO_ROOT`（包含 `site.config.yaml` 与 `scripts/run_daily.py` 的目录）。所有脚本均支持从任意工作目录通过绝对路径调用。

## 模式 A：标准全自动流水线（配置了 LLM API Key 时首选）

```bash
python "{REPO_ROOT}/scripts/run_daily.py" --date YYYY-MM-DD
```

- 省略 `--date` 时，脚本默认按北京时间取最近一个有论文发布的日期（当日尚无论文时自动回退前一日）。
- `fetch_papers.py` 直接消费 HuggingFace `/api/daily_papers` 原生字段（完整 Abstract、GitHub 链接、缩略图、组织与作者），仅在摘要缺失时回退详情页抓取；空结果或 `--max-papers` 调试结果不会写入缓存。
- `summarize.py` 支持断点续跑：已有 `data/daily/{DATE}.json` 中成功的条目会自动跳过，仅补跑新增或失败论文。
- `build_site.py` 会校验 JSON 结构，生成 `site/data/` 索引、跨月检索库 `search.json` 与 `site/feed/atom.xml`。

需要同步到 GitHub Pages 时，检查 `git status` 后提交 `data/daily/{DATE}.json` 与 `site/data/` 并推送 `main` 分支，GitHub Actions 会自动发布站点。

## 模式 B：无外部 API Key 的交互代理模式

当本地未配置 `HF_DAILY_LLM_API_KEY` 时，由当前 Agent 完成总结：

1. **抓取原始元数据**：
   ```bash
   python "{REPO_ROOT}/scripts/fetch_papers.py" --date {DATE} --out "{REPO_ROOT}/out/{DATE}/papers.json"
   ```
2. **分批生成结构化要点**：
   - 读取 `skills/adong-daily-paper/prompts/summarize_paper.md` 与 `skills/adong-daily-paper/references/topic_taxonomy.md`。
   - 若当日论文超过 10 篇，按每批 6–8 篇并行派发子 Agent（Subagents）生成条目，避免单次输出过长导致截断或后半程质量下降。
   - 汇总写入 `{REPO_ROOT}/out/{DATE}/summaries.json`，**顶层结构必须严格符合以下契约**：
     ```json
     {
       "date": "YYYY-MM-DD",
       "summarized_at": "2026-11-27T08:00:00Z",
       "model": "interactive-agent",
       "daily_brief": "1-2句话平实概括当日论文集中的技术子方向与代表性进展",
       "items": [
         { "arxiv_id": "...", "title_zh": "...", "topic": "...", "...": "..." }
       ]
     }
     ```
3. **合并入库、导出 Markdown 并重编静态网页**：
   ```bash
   python "{REPO_ROOT}/scripts/build_site.py" \
     --ingest-papers "{REPO_ROOT}/out/{DATE}/papers.json" \
     --ingest-summaries "{REPO_ROOT}/out/{DATE}/summaries.json"
   python "{REPO_ROOT}/scripts/render_md.py" \
     --in-json "{REPO_ROOT}/data/daily/{DATE}.json" \
     --out-md "{REPO_ROOT}/daily/{DATE}.md"
   cp "{REPO_ROOT}/daily/{DATE}.md" "{REPO_ROOT}/out/{DATE}/report.md"
   ```
4. **同步上线（可选）与对话内反馈规范**：
   - 如需同步至 GitHub Pages 或飞书知识库：可将 `daily/{DATE}.md` 上传至飞书，并 `git add data/daily/{DATE}.json daily/{DATE}.md site/ && git commit && git push` 触发网页更新。
   - 对话内不要把整份 Markdown 刷屏：输出 1 段当日主线概括 + Top 3–5 代表论文简表（含 `arXiv ID`、一句话结论、代码链接），并附上 `daily/{DATE}.md` 文件链接与 GitHub Pages 链接。

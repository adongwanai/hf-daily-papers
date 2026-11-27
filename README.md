# HF Papers · Daily Research Ledger & Survey Archive

Online site: **https://adongwanai.github.io/hf-daily-papers/**  
Atom / RSS feed: **https://adongwanai.github.io/hf-daily-papers/feed/atom.xml**

`hf-daily-papers` collects Hugging Face Daily Papers every day, extracts structured Chinese technical notes (`problem`, `method`, `contribution`, `quantitative result`, and concrete follow-up experiments), writes clean Markdown archives (`daily/YYYY-MM-DD.md`), and publishes a zero-build static web ledger to GitHub Pages.

It also hosts curated multi-month thematic surveys (`data/surveys/`) covering Recursive Self-Improvement (RSI), Agent Harness Self-Evolution, Long-Horizon Harnesses, Harness Benchmarks, World Models, and AI Safety.

---

## Features

- **Dual output (`Markdown + Web Ledger`)**: Every daily run produces `daily/YYYY-MM-DD.md` (with clickable TOC anchors and clean typography for Feishu / Obsidian archiving) alongside `data/daily/YYYY-MM-DD.json` and the static `site/` index.
- **Editorial audit ledger UI**:
  - Interactive publication pulse bar chart across all issues since September 2026.
  - Dual reading density: **Compact Ledger** for scanning 20–40 papers on one screen, or **Expanded Brief** for reading 3-column `Problem / Method / Result` inline.
  - Slide-over dossier drawer with keyboard navigation (`J` / `K` to step papers, `/` to focus search, `Esc` to close) and one-click BibTeX / Markdown copy.
  - Full-archive search across 2,800+ papers and monthly calendar matrices.
  - Two-column survey reader with sticky section outline.
- **Zero frontend build step**: Pure HTML, CSS, and vanilla JS (`site/`). Modifying `site/index.html` or `site/style.css` updates every historical issue immediately without Node.js or bundlers.
- **Fast, resumable pipeline**:
  - Reads Hugging Face `/api/daily_papers` fields directly (abstract, GitHub repo, stars, authors, affiliation), falling back to HTML only when an abstract is missing.
  - Skips empty weekend placeholders and prevents empty or debug runs from polluting local cache.
  - Incremental summarization skips already-processed `arxiv_id` entries on retry.

---

## Repository Layout

```text
hf-daily-papers/
├── site.config.yaml                 # Site metadata, URLs, and focus-track keywords
├── data/
│   ├── daily/YYYY-MM-DD.json        # Structured per-day paper records
│   └── surveys/*.md                 # Multi-month thematic research surveys
├── daily/
│   └── YYYY-MM-DD.md                # Rendered Markdown daily archives
├── site/                            # Static web app served by GitHub Pages
│   ├── index.html
│   ├── style.css
│   ├── app.js
│   ├── data/                        # Generated manifest.json, search.json, daily & survey JSONs
│   └── feed/atom.xml                # Generated Atom feed
├── scripts/
│   ├── fetch_papers.py              # HF daily_papers API fetcher with cache TTL guard
│   ├── summarize.py                 # Concurrent LLM summarizer with resume & daily synthesis
│   ├── render_md.py                 # Clean Markdown report renderer
│   ├── build_site.py                # Compiles data/ into site/data/ and feed/atom.xml
│   ├── run_daily.py                 # End-to-end daily CLI runner
│   ├── send_email.py                # Optional slim email notification linking to Pages
│   └── validate.py                  # Schema and build integrity check
└── skills/
    └── adong-daily-paper/           # Agent skill definition (Codex / Claude Code / Antigravity)
        ├── SKILL.md
        ├── prompts/summarize_paper.md
        └── references/topic_taxonomy.md
```

---

## Quick Start (Local)

```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env with HF_DAILY_LLM_API_KEY, HF_DAILY_LLM_BASE_URL, HF_DAILY_LLM_MODEL

# Run yesterday's HF Daily Papers (fetch -> summarize -> render .md -> rebuild site)
python scripts/run_daily.py

# Or run a specific date
python scripts/run_daily.py --date 2026-11-26

# Preview static site locally
python -m http.server 8080 --directory site
```

---

## Fork & Automated GitHub Pages Deployment

1. Fork this repository and edit `site.config.yaml` with your `repository`, `base_url`, and `focus_keywords`.
2. In **Settings → Pages**, set **Build and deployment → Source** to **GitHub Actions**.
3. In **Settings → Secrets and variables → Actions**, add:
   - Secret `HF_DAILY_LLM_API_KEY` (required for scheduled runs)
   - Optional Variables: `HF_DAILY_LLM_BASE_URL` (default `https://api.deepseek.com`), `HF_DAILY_LLM_MODEL` (default `deepseek-chat`)
   - Optional Secrets for slim email alerts: `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS`, `EMAIL_TO`
4. `.github/workflows/daily.yml` runs daily at `10:07` (`Asia/Shanghai`), commits new `data/daily/{DATE}.json` and `daily/{DATE}.md`, and deploys GitHub Pages.

---

## Using as an Agent Skill

Symlink `skills/adong-daily-paper` into your local agent skill directory:

```bash
ln -s "$(pwd)/skills/adong-daily-paper" ~/.codex/skills/adong-daily-paper
ln -s "$(pwd)/skills/adong-daily-paper" ~/.gemini/config/skills/adong-daily-paper
```

---

## License

Code is released under the [MIT License](LICENSE). Paper abstracts and metadata belong to their respective authors and Hugging Face / arXiv.

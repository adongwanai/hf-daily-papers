from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import Any

from _common import (
    TOPIC_META,
    load_site_config,
    normalize_space,
    normalize_topic,
    project_root,
    safe_slug,
    write_json,
)

ARXIV_RE = re.compile(r"(\d{4}\.\d{4,5})")
LINK_MD_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
EMOJI_PREFIX_RE = re.compile(r"^[^\w\u4e00-\u9fff]+")


def strip_leading_decorations(text: str) -> str:
    return EMOJI_PREFIX_RE.sub("", text.strip()).strip()


def compute_focus_match(fields: list[str], focus_keywords: list[str]) -> bool:
    hay = " ".join(fields).lower()
    return any(kw.lower() in hay for kw in focus_keywords)


def infer_tags(title_zh: str, tldr: str, method: str) -> list[str]:
    combined = f"{title_zh} {tldr} {method}"
    candidates = [
        ("RLHF", r"\bRLHF\b"),
        ("GRPO", r"\bGRPO\b"),
        ("DPO", r"\bDPO\b"),
        ("LoRA", r"\bLoRA\b"),
        ("RAG", r"\bRAG\b"),
        ("VLA", r"\bVLA\b"),
        ("VLM", r"\bVLMs?\b|视觉[- ]?语言"),
        ("Agent", r"\bAgents?\b|智能体"),
        ("Harness", r"\bHarness\b"),
        ("World Model", r"世界模型|\bWorld Models?\b"),
        ("Diffusion", r"\bDiffusion\b|扩散"),
        ("Flow Matching", r"Flow[- ]Matching|流匹配"),
        ("Quantization", r"量化|\bQuantiz"),
        ("KV Cache", r"\bKV[- ]?Cache\b"),
        ("Speculative Decoding", r"投机解码|Speculative Decoding"),
        ("Benchmark", r"\bBench(?:mark)?\b|评测基准|基准"),
        ("CoT / Reasoning", r"思维链|\bCoT\b|数学证明"),
        ("3D / 4D", r"\b3D\b|\b4D\b|三维"),
        ("Safety", r"安全|对齐|幻觉|护栏"),
    ]
    found: list[str] = []
    for label, pat in candidates:
        if re.search(pat, combined, re.I):
            found.append(label)
        if len(found) >= 3:
            break
    return found


def build_auto_brief(papers: list[dict[str, Any]]) -> str:
    if not papers:
        return ""
    by_topic: dict[str, int] = {}
    for p in papers:
        by_topic[p["topic"]] = by_topic.get(p["topic"], 0) + 1
    top_topics = sorted(by_topic.items(), key=lambda kv: kv[1], reverse=True)[:3]
    topic_desc = "、".join(f"{TOPIC_META[k]['label_zh']}（{v} 篇）" for k, v in top_topics)
    top_papers = sorted(papers, key=lambda p: int(p.get("upvotes") or 0), reverse=True)[:2]
    lead_titles = "；".join(p["title_zh"] for p in top_papers)
    return f"当日收录集中于{topic_desc}。高关注度工作包括：{lead_titles}。"


def parse_daily_markdown(md_text: str, fallback_date: str, focus_keywords: list[str]) -> dict[str, Any] | None:
    lines = md_text.splitlines()
    date_match = re.search(r"(202\d-\d{2}-\d{2})", lines[0] if lines else "")
    date_str = date_match.group(1) if date_match else fallback_date

    if "该日尚无论文" in md_text or "共 0 篇" in md_text:
        return None

    gen_match = re.search(r"生成时间\s*[:：]\s*([0-9T:\-Z+.]+)", md_text)
    generated_at = gen_match.group(1) if gen_match else f"{date_str}T02:00:00Z"

    current_topic = "LLM"
    papers: list[dict[str, Any]] = []
    cur: dict[str, Any] | None = None
    sub_mode: str | None = None

    def flush_current() -> None:
        nonlocal cur
        if not cur:
            return
        has_commentary = bool(cur.get("extra_commentary"))
        upvotes = int(cur.get("upvotes") or 0)
        if has_commentary and upvotes >= 50:
            score = 5
        elif has_commentary:
            score = 4
        elif upvotes >= 35:
            score = 4
        elif upvotes >= 10:
            score = 3
        else:
            score = 2
        cur["insight_score"] = score
        cur["tags"] = infer_tags(cur["title_zh"], cur["tldr"], cur["method"])
        cur["focus_match"] = compute_focus_match(
            [cur["title_zh"], cur["tldr"], cur["method"], " ".join(cur["tags"])],
            focus_keywords,
        )
        papers.append(cur)
        cur = None

    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            continue

        if line.startswith("## "):
            header_text = strip_leading_decorations(line[3:])
            if "目录" in header_text:
                sub_mode = "toc"
                continue
            flush_current()
            sub_mode = None
            current_topic = normalize_topic(header_text)
            continue

        if sub_mode == "toc":
            continue

        if line.startswith("### "):
            flush_current()
            sub_mode = None
            title_raw = re.sub(r"^\d+\.\s*", "", line[4:].strip())
            cur = {
                "arxiv_id": "",
                "title": title_raw,
                "title_zh": title_raw,
                "topic": current_topic,
                "hf_url": "",
                "arxiv_url": "",
                "pdf_url": "",
                "github_url": None,
                "github_stars": None,
                "submitter": None,
                "org": None,
                "upvotes": 0,
                "n_authors": None,
                "tldr": "",
                "problem": "",
                "method": "",
                "contribution": "",
                "result": None,
                "extra_commentary": None,
                "plain_explanation": "",
                "ideas_and_insights": [],
                "new_paper_directions": [],
                "summarize_failed": False,
            }
            continue

        if cur is None:
            continue

        if line.startswith("---"):
            sub_mode = None
            continue

        if line.startswith("#### "):
            h4 = line[5:].strip()
            if "通俗解释" in h4:
                sub_mode = "plain"
            elif "idea" in h4.lower() or "insight" in h4.lower():
                sub_mode = "ideas"
            elif "新论文方向" in h4:
                sub_mode = "directions"
            else:
                sub_mode = None
            continue

        if "链接**" in line or line.startswith("**🔗"):
            for label, url in LINK_MD_RE.findall(line):
                lbl = label.strip().lower()
                u = url.strip()
                if lbl == "hf" or "huggingface.co/papers/" in u:
                    cur["hf_url"] = u
                elif lbl == "arxiv" or "arxiv.org/abs/" in u:
                    cur["arxiv_url"] = u
                elif lbl == "pdf" or "arxiv.org/pdf/" in u:
                    cur["pdf_url"] = u
                elif "github" in lbl or "github.com/" in u:
                    cur["github_url"] = u
                m_id = ARXIV_RE.search(u)
                if m_id and not cur["arxiv_id"]:
                    cur["arxiv_id"] = m_id.group(1)
            continue

        if "提交**" in line or line.startswith("**👤"):
            # Handle case where TLDR was concatenated on same line
            if "**TLDR**" in line:
                meta_part, tldr_part = line.split("**TLDR**", 1)
                cur["tldr"] = normalize_space(tldr_part)
            else:
                meta_part = line
            sub_m = re.search(r"提交\*\*\s*([^·*]+)", meta_part)
            if sub_m:
                val = normalize_space(sub_m.group(1))
                cur["submitter"] = None if val in {"未知", "None", ""} else val
            org_m = re.search(r"机构\*\*\s*([^·*]+)", meta_part)
            if org_m:
                cur["org"] = normalize_space(org_m.group(1)) or None
            up_m = re.search(r"⭐\s*(\d+)", meta_part)
            if up_m:
                cur["upvotes"] = int(up_m.group(1))
            au_m = re.search(r"(\d+)\s*位作者", meta_part)
            if au_m:
                cur["n_authors"] = int(au_m.group(1))
            continue

        if line.startswith("**TLDR**"):
            cur["tldr"] = normalize_space(line.replace("**TLDR**", "", 1))
            continue

        if line.startswith("- **问题**"):
            cur["problem"] = normalize_space(line.replace("- **问题**", "", 1))
            continue
        if line.startswith("- **方法**"):
            cur["method"] = normalize_space(line.replace("- **方法**", "", 1))
            continue
        if line.startswith("- **贡献**"):
            cur["contribution"] = normalize_space(line.replace("- **贡献**", "", 1))
            continue
        if line.startswith("- **结果**"):
            val = normalize_space(line.replace("- **结果**", "", 1))
            cur["result"] = val if val else None
            continue

        if line.startswith(">") and "点评**" in line:
            cleaned_c = re.sub(r"^>\s*(?:💡\s*)?\*\*点评\*\*\s*", "", line)
            cur["extra_commentary"] = normalize_space(cleaned_c) or None
            continue

        if line.startswith("⚠️ 自动总结失败") or "本报告由 hf-daily-paper" in line or "抓取失败" in line:
            if line.startswith("⚠️ 自动总结失败"):
                cur["summarize_failed"] = True
            continue

        if sub_mode == "plain":
            cur["plain_explanation"] = normalize_space((cur["plain_explanation"] + " " + line).strip())
        elif sub_mode == "ideas" and line.startswith("- "):
            cur["ideas_and_insights"].append(normalize_space(line[2:]))
        elif sub_mode == "directions" and line.startswith("- "):
            cur["new_paper_directions"].append(normalize_space(line[2:]))

    flush_current()
    if not papers:
        return None

    for idx, p in enumerate(papers, start=1):
        if not p["arxiv_id"]:
            p["arxiv_id"] = f"{date_str.replace('-', '')}.{idx:04d}"
        if not p["hf_url"] and re.match(r"^\d{4}\.\d{4,5}$", p["arxiv_id"]):
            p["hf_url"] = f"https://huggingface.co/papers/{p['arxiv_id']}"
        if not p["arxiv_url"] and re.match(r"^\d{4}\.\d{4,5}$", p["arxiv_id"]):
            p["arxiv_url"] = f"https://arxiv.org/abs/{p['arxiv_id']}"
        if not p["pdf_url"] and re.match(r"^\d{4}\.\d{4,5}$", p["arxiv_id"]):
            p["pdf_url"] = f"https://arxiv.org/pdf/{p['arxiv_id']}"

    return {
        "date": date_str,
        "generated_at": generated_at,
        "count": len(papers),
        "total_upvotes": sum(int(p.get("upvotes") or 0) for p in papers),
        "code_count": sum(1 for p in papers if p.get("github_url")),
        "high_signal_count": sum(1 for p in papers if int(p.get("insight_score") or 0) >= 4),
        "daily_brief": build_auto_brief(papers),
        "list_url": f"https://huggingface.co/papers/date/{date_str}",
        "papers": papers,
    }


SURVEY_SLUG_MAP = [
    ("00 分类总览", "00-taxonomy-overview", "分类总览", "Overview"),
    ("01 RSI", "01-recursive-self-improvement", "RSI 递归自我改进", "Recursive Self-Improvement"),
    ("02 Harness自进化", "02-harness-evolution", "Harness 自进化", "Harness Self-Evolution"),
    ("03 长程Harness", "03-long-horizon-harness", "长程 Harness", "Long-Horizon Harness"),
    ("04 Agent Harness Benchmark", "04-harness-benchmarks", "Agent Harness 评测基准", "Harness Benchmarks"),
    ("World Model", "05-world-models", "World Model 专题", "World Models"),
    ("AI安全", "06-ai-safety", "AI 安全与对齐专题", "AI Safety & Alignment"),
]


def import_surveys(raw_topics_dir: Path, out_surveys_dir: Path) -> int:
    out_surveys_dir.mkdir(parents=True, exist_ok=True)
    count = 0
    for md_file in sorted(raw_topics_dir.glob("*.md")):
        stem = md_file.stem
        slug = safe_slug(stem)
        short_zh = stem
        short_en = stem
        order = 99
        for idx, (prefix, target_slug, zh_t, en_t) in enumerate(SURVEY_SLUG_MAP):
            if prefix in stem:
                slug = target_slug
                short_zh = zh_t
                short_en = en_t
                order = idx
                break
        text = md_file.read_text(encoding="utf-8").strip()
        # Strip residual unresolved <sheet> tags if any remain
        text = re.sub(r"<sheet[^>]*></sheet>", "", text)
        dest = out_surveys_dir / f"{slug}.md"
        dest.write_text(text + "\n", encoding="utf-8")
        meta_dest = out_surveys_dir / f"{slug}.meta.json"
        period_m = re.search(r"(202\d-\d{2}-\d{2})\s*[至到~-]\s*(202\d-\d{2}-\d{2})", stem + "\n" + text[:400])
        period = f"{period_m.group(1)} — {period_m.group(2)}" if period_m else "2026 Q3–Q4"
        paper_links = set(ARXIV_RE.findall(text))
        write_json(
            {
                "slug": slug,
                "order": order,
                "title_zh": short_zh,
                "title_en": short_en,
                "full_title": text.splitlines()[0].lstrip("# ").strip() if text else short_zh,
                "period": period,
                "paper_count": len(paper_links),
            },
            meta_dest,
        )
        count += 1
    return count


def main() -> int:
    parser = argparse.ArgumentParser(description="Parse Feishu raw Markdown archive into structured repo data.")
    parser.add_argument("--raw-daily-dir", required=True)
    parser.add_argument("--raw-topics-dir", required=True)
    parser.add_argument("--out-data-dir", default=str(project_root() / "data"))
    args = parser.parse_args()

    cfg = load_site_config()
    focus_keywords = cfg.get("focus_keywords") or []
    out_data = Path(args.out_data_dir)
    daily_out = out_data / "daily"
    surveys_out = out_data / "surveys"
    daily_out.mkdir(parents=True, exist_ok=True)

    kept_days = 0
    skipped_empty = 0
    total_papers = 0

    for md_path in sorted(Path(args.raw_daily_dir).glob("*.md")):
        payload = parse_daily_markdown(md_path.read_text(encoding="utf-8"), md_path.stem, focus_keywords)
        if payload is None:
            skipped_empty += 1
            continue
        write_json(payload, daily_out / f"{payload['date']}.json")
        kept_days += 1
        total_papers += payload["count"]

    survey_cnt = import_surveys(Path(args.raw_topics_dir), surveys_out)
    print(
        f"[parse] imported {kept_days} active daily issues ({total_papers} papers, skipped {skipped_empty} empty days) and {survey_cnt} surveys."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

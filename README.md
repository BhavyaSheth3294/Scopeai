# 🔭 ScopeAI — AI Product Gap Finder

**Enter any industry. Get a strategy brief with buildable AI product opportunities — in seconds.**

ScopeAI scans an industry and generates a structured gap analysis: who the key players are, where AI is already being applied, what pain points remain unsolved, and — most importantly — **whitespace opportunities** ranked by feasibility, impact, and effort.

Built for PMs, founders, and students who keep asking: *"What should I build?"*

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.38+-FF4B4B?logo=streamlit&logoColor=white)
![Claude](https://img.shields.io/badge/Powered%20by-Claude%20API-blueviolet)

---

## Problem

PMs and builders waste hours browsing Product Hunt, reading reports, and scanning TechCrunch trying to answer one question: **where are the gaps?** There's no structured way to scan an industry and surface where AI could create real value — ranked by what's actually buildable.

## User Persona

| Who | Need |
|-----|------|
| **Aspiring PMs** | Portfolio projects that demonstrate strategic thinking |
| **Indie hackers** | Validated ideas they can ship in a weekend |
| **Students** | Structured ideation for capstones and hackathons |
| **Mentors & educators** | Teaching tool for product strategy workshops |

## What ScopeAI Generates

For any industry you enter, you get:

- **Industry Overview** — market size, AI penetration, growth rate
- **Key Players** — mapped by AI maturity (Low / Medium / High)
- **Current AI Applications** — what's already being built and adoption stage
- **Pain Points** — unsolved problems ranked by severity
- **Whitespace Opportunities** — buildable product ideas with feasibility × impact scoring
- **Build Recommendation** — the #1 pick with MVP scope and suggested tech stack

## Quick Start

```bash
# Clone
git clone https://github.com/BhavyaSheth3294/scopeai.git
cd scopeai

# Install
pip install -r requirements.txt

# Run
export ANTHROPIC_API_KEY="sk-ant-..."
streamlit run app.py
```

Or enter your API key directly in the app UI.

## Architecture

```
User Input (industry name)
        │
        ▼
┌─────────────────┐
│  Streamlit UI   │  ← Dark-themed dashboard with metrics, cards, badges
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Claude API     │  ← Structured JSON generation via system prompt
│  (Sonnet 4)     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Rendered Brief │  ← Gap analysis with actionable recommendations
└─────────────────┘
```

**Design decisions:**
- **Single-file app** — low barrier to contribute, easy to fork
- **Structured JSON output** — system prompt enforces schema; no post-processing needed
- **No database** — stateless by design; every query is fresh analysis
- **Dark UI** — terminal-aesthetic signals "this is a builder's tool"

## Competitive Landscape

| Tool | What It Does | Gap |
|------|-------------|-----|
| ChatGPT / Claude chat | General Q&A | No structured framework, no ranking |
| CB Insights | Market research reports | Expensive, not actionable for builders |
| Product Hunt | Browse what's launched | Shows what exists, not what's missing |
| **ScopeAI** | **Structured gap analysis with buildable recs** | **This.** |

## V2 Roadmap

- [ ] **Export to PDF** — one-click strategy brief download
- [ ] **Compare mode** — analyze 2 industries side-by-side
- [ ] **Trend tracking** — save analyses over time, track how gaps evolve
- [ ] **Community board** — let users upvote opportunities others have found
- [ ] **Auto-PRD** — generate a full product requirements doc for any opportunity

## Metrics (if this were a real product)

| Metric | What It Measures |
|--------|-----------------|
| Analyses per user per week | Engagement / stickiness |
| Click-through on "Build Recommendation" | Actionability of output |
| Return rate within 7 days | Value delivered |
| GitHub stars / forks | Community resonance |

## Tech Stack

- **Frontend:** Streamlit
- **AI Engine:** Anthropic Claude API (Sonnet 4)
- **Language:** Python 3.9+
- **Deployment:** Streamlit Cloud / any Python host

## License

MIT — fork it, ship it, make it yours.

---

*Built by Bhavya Sheth — product manager, builder, mentor.*
*Part of a series shipping one AI product every other day.*

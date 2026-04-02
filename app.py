"""
ScopeAI — AI Product Gap Finder
Paste an industry. Get a strategy brief.
Built by Bhavya Sheth | github.com/BhavyaSheth3294/scopeai
"""

import streamlit as st
import anthropic
import json
import os

# ── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ScopeAI — AI Product Gap Finder",
    page_icon="🔭",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom Styling ───────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=DM+Sans:wght@400;500;600;700&display=swap');

    /* Global */
    .stApp {
        background: #06080d;
        color: #e2e8f0;
    }
    .main .block-container {
        max-width: 1100px;
        padding-top: 2rem;
    }

    /* Hero */
    .hero-title {
        font-family: 'JetBrains Mono', monospace;
        font-size: 2.8rem;
        font-weight: 700;
        letter-spacing: -1px;
        background: linear-gradient(135deg, #10b981, #3b82f6, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0;
        line-height: 1.1;
    }
    .hero-sub {
        font-family: 'DM Sans', sans-serif;
        font-size: 1.1rem;
        color: #64748b;
        margin-top: 8px;
        margin-bottom: 2rem;
    }

    /* Input */
    .stTextInput > div > div > input {
        background: rgba(255,255,255,0.03) !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        border-radius: 8px !important;
        color: #e2e8f0 !important;
        font-family: 'DM Sans', sans-serif !important;
        font-size: 1.05rem !important;
        padding: 14px 18px !important;
    }
    .stTextInput > div > div > input:focus {
        border-color: #10b981 !important;
        box-shadow: 0 0 0 2px rgba(16,185,129,0.15) !important;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #10b981, #059669) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        font-family: 'JetBrains Mono', monospace !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
        letter-spacing: 1px !important;
        text-transform: uppercase !important;
        padding: 12px 32px !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 4px 20px rgba(16,185,129,0.3) !important;
    }

    /* Section Cards */
    .section-card {
        background: rgba(255,255,255,0.02);
        border: 1px solid rgba(255,255,255,0.06);
        border-radius: 10px;
        padding: 24px;
        margin-bottom: 20px;
    }
    .section-card-highlight {
        background: rgba(16,185,129,0.04);
        border: 1px solid rgba(16,185,129,0.2);
        border-radius: 10px;
        padding: 24px;
        margin-bottom: 20px;
    }
    .section-header {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 2px;
        text-transform: uppercase;
        color: #94a3b8;
        margin-bottom: 16px;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    /* Badges */
    .badge {
        display: inline-block;
        padding: 2px 10px;
        border-radius: 4px;
        font-size: 0.68rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        text-transform: uppercase;
        font-family: 'JetBrains Mono', monospace;
    }
    .badge-high { background: rgba(239,68,68,0.12); color: #f87171; border: 1px solid rgba(239,68,68,0.25); }
    .badge-medium { background: rgba(251,191,36,0.12); color: #fbbf24; border: 1px solid rgba(251,191,36,0.25); }
    .badge-low { background: rgba(16,185,129,0.12); color: #34d399; border: 1px solid rgba(16,185,129,0.25); }
    .badge-early { background: rgba(147,130,220,0.12); color: #a78bfa; border: 1px solid rgba(147,130,220,0.25); }
    .badge-growing { background: rgba(59,130,246,0.12); color: #60a5fa; border: 1px solid rgba(59,130,246,0.25); }
    .badge-mature { background: rgba(16,185,129,0.12); color: #34d399; border: 1px solid rgba(16,185,129,0.25); }
    .badge-weekend { background: rgba(16,185,129,0.12); color: #34d399; border: 1px solid rgba(16,185,129,0.25); }
    .badge-sprint { background: rgba(251,191,36,0.12); color: #fbbf24; border: 1px solid rgba(251,191,36,0.25); }
    .badge-quarter { background: rgba(239,68,68,0.12); color: #f87171; border: 1px solid rgba(239,68,68,0.25); }

    /* Grid items */
    .player-card, .opp-card {
        background: rgba(255,255,255,0.02);
        border: 1px solid rgba(255,255,255,0.06);
        border-radius: 8px;
        padding: 14px;
        margin-bottom: 10px;
    }
    .opp-card-top {
        background: rgba(16,185,129,0.06);
        border: 1px solid rgba(16,185,129,0.2);
        border-radius: 8px;
        padding: 14px;
        margin-bottom: 10px;
    }
    .card-title {
        font-family: 'DM Sans', sans-serif;
        font-size: 0.95rem;
        font-weight: 600;
        color: #e2e8f0;
        margin-bottom: 4px;
    }
    .card-desc {
        font-family: 'DM Sans', sans-serif;
        font-size: 0.82rem;
        color: #94a3b8;
        line-height: 1.5;
    }
    .meta-row {
        display: flex;
        gap: 8px;
        margin-top: 8px;
        flex-wrap: wrap;
    }

    /* Metric box */
    .metric-box {
        text-align: center;
        padding: 16px;
        background: rgba(255,255,255,0.02);
        border: 1px solid rgba(255,255,255,0.06);
        border-radius: 8px;
    }
    .metric-value {
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.5rem;
        font-weight: 700;
        color: #10b981;
    }
    .metric-label {
        font-family: 'DM Sans', sans-serif;
        font-size: 0.75rem;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-top: 4px;
    }

    /* Recommendation box */
    .reco-box {
        background: linear-gradient(135deg, rgba(16,185,129,0.08), rgba(59,130,246,0.06));
        border: 1px solid rgba(16,185,129,0.25);
        border-radius: 10px;
        padding: 24px;
    }
    .reco-title {
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.3rem;
        font-weight: 700;
        color: #10b981;
        margin-bottom: 12px;
    }
    .reco-text {
        font-family: 'DM Sans', sans-serif;
        font-size: 0.9rem;
        color: #cbd5e1;
        line-height: 1.7;
    }

    /* Pain bar */
    .pain-bar {
        height: 4px;
        border-radius: 2px;
        margin-top: 8px;
    }
    .pain-high { background: linear-gradient(90deg, #ef4444, #f87171); width: 100%; }
    .pain-medium { background: linear-gradient(90deg, #f59e0b, #fbbf24); width: 66%; }
    .pain-low { background: linear-gradient(90deg, #10b981, #34d399); width: 33%; }

    /* Footer */
    .footer {
        text-align: center;
        padding: 40px 0 20px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.7rem;
        color: #334155;
        letter-spacing: 1px;
    }

    /* Hide streamlit defaults */
    #MainMenu, footer, header {visibility: hidden;}
    .stDeployButton {display: none;}

    /* Spinner */
    .stSpinner > div > div {
        border-top-color: #10b981 !important;
    }
</style>
""", unsafe_allow_html=True)


# ── System Prompt ────────────────────────────────────────────────────────────
SYSTEM_PROMPT = """You are ScopeAI, an elite product strategy analyst. Given an industry, produce a comprehensive AI product gap analysis.

You MUST respond ONLY in valid JSON with NO markdown, NO backticks, NO preamble.

The JSON must follow this exact structure:
{
  "industry": "string",
  "overview": "2-3 sentence industry overview focusing on current state and trajectory",
  "market_size": "estimated market size string like '$450B' or '$12.5B'",
  "ai_penetration": "estimated AI adoption percentage like '15%' or '38%'",
  "growth_rate": "YoY growth rate like '12.5%'",
  "key_players": [
    {"name": "string", "description": "what they do in 10-15 words", "ai_maturity": "Low|Medium|High"}
  ],
  "current_ai_applications": [
    {"application": "string", "adoption": "Early|Growing|Mature", "description": "15-20 words"}
  ],
  "pain_points": [
    {"pain": "string", "severity": "High|Medium|Low", "description": "15-20 words on why this hurts"}
  ],
  "whitespace_opportunities": [
    {
      "opportunity": "string - catchy product name idea",
      "description": "20-30 words on what this product would do",
      "feasibility": "High|Medium|Low",
      "impact": "High|Medium|Low",
      "effort": "Weekend|Sprint|Quarter",
      "why_now": "10-15 words on why this is timely"
    }
  ],
  "build_recommendation": {
    "top_pick": "string - the #1 opportunity name from above",
    "reasoning": "30-40 words on why a PM should build this first",
    "mvp_scope": "20-30 words describing the simplest viable version",
    "tech_stack_suggestion": "string"
  }
}

Return exactly 4-5 key players, 3-4 current AI applications, 4-5 pain points, and 4-5 whitespace opportunities.
Be specific, data-informed, and opinionated.
The opportunities should be genuinely buildable weekend/sprint projects, not vague platform ideas."""


# ── Helper Functions ─────────────────────────────────────────────────────────
def get_badge_class(value: str) -> str:
    return f"badge-{value.lower()}"


def analyze_industry(industry: str) -> dict:
    """Call Claude API to generate industry analysis."""
    client = anthropic.Anthropic(api_key=st.session_state.api_key)

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=4000,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": f"Analyze this industry for AI product gaps: {industry}",
            }
        ],
    )

    raw = message.content[0].text
    # Clean potential markdown wrapping
    raw = raw.strip()
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1] if "\n" in raw else raw[3:]
    if raw.endswith("```"):
        raw = raw[:-3]
    raw = raw.strip()

    return json.loads(raw)


def render_results(data: dict):
    """Render the full analysis dashboard."""

    # ── Overview Banner ──────────────────────────────────────────────────
    st.markdown(f"""
    <div class="section-card" style="margin-top: 10px;">
        <div class="section-header">🔭 INDUSTRY OVERVIEW — {data['industry'].upper()}</div>
        <p class="card-desc" style="font-size: 0.95rem; line-height: 1.7; color: #cbd5e1;">
            {data['overview']}
        </p>
    </div>
    """, unsafe_allow_html=True)

    # ── Metrics Row ──────────────────────────────────────────────────────
    m1, m2, m3 = st.columns(3)
    with m1:
        st.markdown(f"""
        <div class="metric-box">
            <div class="metric-value">{data.get('market_size', 'N/A')}</div>
            <div class="metric-label">Market Size</div>
        </div>
        """, unsafe_allow_html=True)
    with m2:
        st.markdown(f"""
        <div class="metric-box">
            <div class="metric-value">{data.get('ai_penetration', 'N/A')}</div>
            <div class="metric-label">AI Penetration</div>
        </div>
        """, unsafe_allow_html=True)
    with m3:
        st.markdown(f"""
        <div class="metric-box">
            <div class="metric-value">{data.get('growth_rate', 'N/A')}</div>
            <div class="metric-label">YoY Growth</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Two Column Layout ────────────────────────────────────────────────
    col_left, col_right = st.columns(2)

    # ── Key Players ──────────────────────────────────────────────────────
    with col_left:
        st.markdown("""<div class="section-header">🏢 KEY PLAYERS</div>""", unsafe_allow_html=True)
        for p in data.get("key_players", []):
            badge_cls = get_badge_class(p['ai_maturity'])
            st.markdown(f"""
            <div class="player-card">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <span class="card-title">{p['name']}</span>
                    <span class="badge {badge_cls}">AI: {p['ai_maturity']}</span>
                </div>
                <div class="card-desc">{p['description']}</div>
            </div>
            """, unsafe_allow_html=True)

    # ── Current AI Applications ──────────────────────────────────────────
    with col_right:
        st.markdown("""<div class="section-header">🤖 CURRENT AI APPLICATIONS</div>""", unsafe_allow_html=True)
        for a in data.get("current_ai_applications", []):
            badge_cls = get_badge_class(a['adoption'])
            st.markdown(f"""
            <div class="player-card">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <span class="card-title">{a['application']}</span>
                    <span class="badge {badge_cls}">{a['adoption']}</span>
                </div>
                <div class="card-desc">{a['description']}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Pain Points ──────────────────────────────────────────────────────
    st.markdown("""
    <div class="section-card">
        <div class="section-header">🔥 PAIN POINTS</div>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    pain_cols = st.columns(len(data.get("pain_points", [])))
    for i, pain in enumerate(data.get("pain_points", [])):
        with pain_cols[i]:
            bar_cls = f"pain-{pain['severity'].lower()}"
            badge_cls = get_badge_class(pain['severity'])
            st.markdown(f"""
            <div class="player-card">
                <div class="card-title" style="font-size: 0.85rem;">{pain['pain']}</div>
                <div class="card-desc" style="font-size: 0.78rem; margin-top: 6px;">{pain['description']}</div>
                <div class="meta-row">
                    <span class="badge {badge_cls}">{pain['severity']} severity</span>
                </div>
                <div class="pain-bar {bar_cls}"></div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Whitespace Opportunities ─────────────────────────────────────────
    st.markdown("""<div class="section-header">💡 WHITESPACE OPPORTUNITIES</div>""", unsafe_allow_html=True)

    top_pick = data.get("build_recommendation", {}).get("top_pick", "")

    for opp in data.get("whitespace_opportunities", []):
        is_top = opp["opportunity"].lower() == top_pick.lower()
        card_class = "opp-card-top" if is_top else "opp-card"
        star = " ⭐ TOP PICK" if is_top else ""

        feasibility_cls = get_badge_class(opp['feasibility'])
        impact_cls = get_badge_class(opp['impact'])
        effort_cls = get_badge_class(opp['effort'])

        st.markdown(f"""
        <div class="{card_class}">
            <div class="card-title" style="font-size: 1rem;">
                {opp['opportunity']}{f'<span style="color: #10b981; font-size: 0.75rem; margin-left: 8px;">{star}</span>' if star else ''}
            </div>
            <div class="card-desc" style="margin-top: 6px;">{opp['description']}</div>
            <div class="card-desc" style="margin-top: 6px; color: #10b981; font-style: italic;">
                ⏰ Why now: {opp['why_now']}
            </div>
            <div class="meta-row">
                <span class="badge {feasibility_cls}">Feasibility: {opp['feasibility']}</span>
                <span class="badge {impact_cls}">Impact: {opp['impact']}</span>
                <span class="badge {effort_cls}">Effort: {opp['effort']}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Build Recommendation ─────────────────────────────────────────────
    reco = data.get("build_recommendation", {})
    if reco:
        st.markdown(f"""
        <div class="reco-box">
            <div class="section-header">🚀 BUILD RECOMMENDATION</div>
            <div class="reco-title">{reco.get('top_pick', '')}</div>
            <div class="reco-text">
                <strong style="color: #10b981;">Why this?</strong> {reco.get('reasoning', '')}<br><br>
                <strong style="color: #3b82f6;">MVP Scope:</strong> {reco.get('mvp_scope', '')}<br><br>
                <strong style="color: #a78bfa;">Suggested Stack:</strong> {reco.get('tech_stack_suggestion', '')}
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ── Footer ───────────────────────────────────────────────────────────
    st.markdown("""
    <div class="footer">
        SCOPEAI — BUILT WITH ANTHROPIC CLAUDE · OPEN SOURCE ON GITHUB
    </div>
    """, unsafe_allow_html=True)


# ── Main App ─────────────────────────────────────────────────────────────────
def main():
    # Hero
    st.markdown("""
    <div class="hero-title">ScopeAI</div>
    <div class="hero-sub">
        Enter any industry. Get an AI-powered gap analysis with buildable product opportunities — in seconds.
    </div>
    """, unsafe_allow_html=True)

    # API Key handling
    if "api_key" not in st.session_state:
        st.session_state.api_key = os.environ.get("ANTHROPIC_API_KEY", "")

    if not st.session_state.api_key:
        with st.expander("🔑 Enter your Anthropic API Key", expanded=True):
            key_input = st.text_input(
                "API Key",
                type="password",
                placeholder="sk-ant-...",
                help="Get your key at console.anthropic.com",
            )
            if key_input:
                st.session_state.api_key = key_input
                st.rerun()
        st.stop()

    # Input
    col_input, col_btn = st.columns([4, 1])
    with col_input:
        industry = st.text_input(
            "Industry",
            placeholder="e.g. Real Estate, Healthcare Billing, Logistics, EdTech...",
            label_visibility="collapsed",
        )
    with col_btn:
        analyze_btn = st.button("ANALYZE →", use_container_width=True)

    # Example chips
    st.markdown("<div style='margin-top: -10px; margin-bottom: 20px;'>", unsafe_allow_html=True)
    chip_cols = st.columns(6)
    examples = ["Real Estate", "Healthcare", "EdTech", "Logistics", "Legal Tech", "FinTech"]
    selected_example = None
    for i, ex in enumerate(examples):
        with chip_cols[i]:
            if st.button(ex, key=f"chip_{ex}", use_container_width=True):
                selected_example = ex
    st.markdown("</div>", unsafe_allow_html=True)

    # Determine what to analyze
    query = selected_example or (industry if analyze_btn else None)

    if query:
        with st.spinner(f"🔭 Scanning {query} for AI product gaps..."):
            try:
                data = analyze_industry(query)
                st.session_state.last_result = data
            except json.JSONDecodeError as e:
                st.error(f"Failed to parse AI response. Please try again. Error: {e}")
                return
            except anthropic.APIError as e:
                st.error(f"API Error: {e}")
                return
            except Exception as e:
                st.error(f"Something went wrong: {e}")
                return

    # Render stored results
    if "last_result" in st.session_state:
        render_results(st.session_state.last_result)


if __name__ == "__main__":
    main()

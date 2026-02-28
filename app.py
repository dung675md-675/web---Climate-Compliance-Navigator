"""
Climate Compliance Navigator - Main Application v5.0
"""
import re as _re
import streamlit as st
import streamlit.components.v1 as components
from data.regulations import get_data, INDUSTRIES, MARKETS

# ─── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Climate Compliance Navigator",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─── Session State ─────────────────────────────────────────────────────────────
if "search_done" not in st.session_state:
    st.session_state.search_done = False
if "result_industry" not in st.session_state:
    st.session_state.result_industry = None
if "result_market" not in st.session_state:
    st.session_state.result_market = None

# ─── CSS ──────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

* { box-sizing: border-box; }
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; background: #F0F5F0; color: #1a2e1a; }
.stApp { background: #F0F5F0; }
#MainMenu, footer, header, .stDeployButton { visibility: hidden; }

/* ─── Hero ─── */
.hero-section { position:relative; border-radius:0 0 2.5rem 2.5rem; margin:-4rem -4rem 2.5rem -4rem; overflow:hidden; min-height:300px; }
.hero-bg { position:absolute; inset:0; background:linear-gradient(135deg,#0a3d1f 0%,#1a6b35 40%,#2d8a50 70%,#3da86a 100%); }
.hero-img-overlay { position:absolute; inset:0; background-image:url('https://images.unsplash.com/photo-1448375240586-882707db888b?w=1400&q=80'); background-size:cover; background-position:center 40%; opacity:0.2; mix-blend-mode:luminosity; }
.hero-gradient-overlay { position:absolute; inset:0; background:linear-gradient(135deg,rgba(10,61,31,0.93) 0%,rgba(26,107,53,0.82) 50%,rgba(45,138,80,0.7) 100%); }
.hero-dots { position:absolute; inset:0; background-image:radial-gradient(circle,rgba(255,255,255,0.07) 1px,transparent 1px); background-size:26px 26px; }
.hero-glow { position:absolute; top:-80px; right:-60px; width:380px; height:380px; background:radial-gradient(circle,rgba(125,220,158,0.14) 0%,transparent 60%); border-radius:50%; }
.hero-content { position:relative; z-index:10; padding:3rem 3rem 3.5rem; display:flex; align-items:center; gap:3rem; }
.hero-text { flex:1; min-width:0; }
.hero-badge { display:inline-block; background:rgba(255,255,255,0.12); border:1px solid rgba(255,255,255,0.22); color:#a8f0c0; padding:0.3rem 0.9rem; border-radius:2rem; font-size:0.76rem; font-weight:500; letter-spacing:0.08em; text-transform:uppercase; margin-bottom:1rem; }
.hero-title { font-family:'Syne',sans-serif; font-size:2.6rem; font-weight:800; color:#fff; margin:0 0 0.7rem 0; line-height:1.15; letter-spacing:-0.02em; text-shadow:0 2px 20px rgba(0,0,0,0.3); }
.hero-title span { color:#7ddc9e; }
.hero-subtitle { font-size:1rem; color:rgba(255,255,255,0.73); margin:0; font-weight:300; max-width:460px; line-height:1.65; }
.hero-stats { display:flex; gap:1rem; margin-top:2rem; flex-wrap:wrap; }
.stat-item { background:rgba(255,255,255,0.1); border:1px solid rgba(255,255,255,0.15); border-radius:0.9rem; padding:0.7rem 1.1rem; text-align:center; }
.stat-num { font-family:'Syne',sans-serif; font-size:1.5rem; font-weight:700; color:#7ddc9e; display:block; }
.stat-label { font-size:0.67rem; color:rgba(255,255,255,0.58); text-transform:uppercase; letter-spacing:0.05em; }
.hero-image-card { flex-shrink:0; width:260px; height:185px; border-radius:1.2rem; overflow:hidden; border:2px solid rgba(255,255,255,0.2); box-shadow:0 16px 50px rgba(0,0,0,0.35); position:relative; }
.hero-image-card img { width:100%; height:100%; object-fit:cover; }
.hero-image-card-label { position:absolute; bottom:0; left:0; right:0; background:linear-gradient(transparent,rgba(0,40,15,0.88)); color:white; font-size:0.7rem; font-weight:500; padding:1.2rem 0.8rem 0.6rem; }

/* ─── Search Card ─── */
.search-card { background:white; border-radius:1.2rem; padding:1.6rem 2rem; box-shadow:0 4px 24px rgba(0,80,30,0.09); border:1px solid rgba(0,120,40,0.08); margin-bottom:2rem; }
.search-title { font-family:'Syne',sans-serif; font-size:1rem; font-weight:700; color:#1a2e1a; margin:0 0 1rem 0; }

/* ─── Sections ─── */
.section-header { display:flex; align-items:center; gap:0.7rem; margin-bottom:1.1rem; }
.section-icon { width:34px; height:34px; border-radius:9px; display:flex; align-items:center; justify-content:center; font-size:1rem; flex-shrink:0; }
.icon-reg { background:#e8f5e9; }
.icon-check { background:#e3f2fd; }
.icon-risk { background:#fff3e0; }
.section-title { font-family:'Syne',sans-serif; font-size:1.05rem; font-weight:700; color:#1a2e1a; margin:0; }
.section-count { margin-left:auto; background:#e8f5e9; color:#2e7d32; font-size:0.7rem; font-weight:600; padding:0.18rem 0.6rem; border-radius:1rem; }

/* ─── Regulation Cards ─── */
.reg-card { background:white; border-radius:1rem; padding:1.1rem 1.3rem; margin-bottom:0.75rem; border-left:4px solid #e0e0e0; box-shadow:0 2px 8px rgba(0,0,0,0.05); transition:transform 0.18s,box-shadow 0.18s; }
.reg-card:hover { transform:translateY(-2px); box-shadow:0 6px 20px rgba(0,0,0,0.09); }
.reg-card.high { border-left-color:#e53935; }
.reg-card.medium { border-left-color:#fb8c00; }
.reg-card.low { border-left-color:#43a047; }
.reg-header { display:flex; align-items:flex-start; justify-content:space-between; gap:1rem; margin-bottom:0.4rem; }
.reg-name { font-family:'Syne',sans-serif; font-size:0.92rem; font-weight:700; color:#1a2e1a; margin:0; }
.reg-code { font-size:0.7rem; font-weight:500; color:#616161; background:#f5f5f5; padding:0.12rem 0.45rem; border-radius:0.35rem; white-space:nowrap; }
.reg-desc { font-size:0.84rem; color:#455a44; margin:0 0 0.55rem 0; line-height:1.52; }
.reg-footer { display:flex; align-items:center; gap:0.9rem; }
.reg-date { font-size:0.73rem; color:#757575; }
.reg-date strong { color:#424242; }
.severity-badge { font-size:0.68rem; font-weight:600; padding:0.15rem 0.55rem; border-radius:0.75rem; text-transform:uppercase; letter-spacing:0.04em; }
.severity-high { background:#ffebee; color:#c62828; }
.severity-medium { background:#fff3e0; color:#e65100; }
.severity-low { background:#e8f5e9; color:#2e7d32; }

/* ─── Risk Alerts ─── */
.risk-alert { display:flex; gap:0.8rem; align-items:flex-start; padding:0.9rem 1.1rem; border-radius:0.85rem; margin-bottom:0.65rem; }
.risk-alert.red { background:linear-gradient(135deg,#fff5f5,#ffebee); border:1px solid #ffcdd2; }
.risk-alert.yellow { background:linear-gradient(135deg,#fffef0,#fff8e1); border:1px solid #ffe082; }
.risk-icon { font-size:1.1rem; flex-shrink:0; margin-top:2px; }
.risk-text { font-size:0.855rem; line-height:1.52; }
.risk-alert.red .risk-text { color:#b71c1c; }
.risk-alert.yellow .risk-text { color:#795548; }
.risk-level { font-size:0.67rem; font-weight:700; text-transform:uppercase; letter-spacing:0.07em; margin-bottom:0.15rem; }
.risk-alert.red .risk-level { color:#e53935; }
.risk-alert.yellow .risk-level { color:#f9a825; }

/* ─── Checkbox ─── */
div[data-testid="stCheckbox"] { background:white; border-radius:0.7rem; padding:0.7rem 1rem !important; margin-bottom:0.5rem !important; border:1px solid #c8e6c9; box-shadow:0 1px 5px rgba(0,0,0,0.05); transition:background 0.15s,border-color 0.15s; }
div[data-testid="stCheckbox"]:hover { background:#f0fbf2; border-color:#81c784; }
div[data-testid="stCheckbox"] label { font-size:0.88rem !important; color:#1b3a1f !important; cursor:pointer !important; line-height:1.5 !important; font-weight:500 !important; }
div[data-testid="stCheckbox"] label p { color:#1b3a1f !important; font-size:0.88rem !important; margin:0 !important; }
div[data-testid="stCheckbox"] label strong { color:#0d2b11 !important; font-weight:700 !important; }
div[data-testid="stCheckbox"] label em { color:#2e7d32 !important; font-style:normal !important; font-weight:500 !important; }
div[data-testid="stCheckbox"]:has(input:checked) { background:#f0fbf2; border-color:#a5d6a7; }
div[data-testid="stCheckbox"]:has(input:checked) label { color:#558b5e !important; }
div[data-testid="stCheckbox"]:has(input:checked) label strong { color:#558b5e !important; text-decoration:line-through; text-decoration-color:#81c784; }

/* ─── Empty state ─── */
.empty-state { text-align:center; padding:3rem 2rem; color:#9e9e9e; }
.empty-state h3 { font-family:'Syne',sans-serif; font-size:1.15rem; color:#616161; margin:1rem 0 0.5rem 0; }

/* ─── Selectbox: chữ đã chọn → đen đậm ─── */
div[data-testid="stSelectbox"] label { font-family:'DM Sans',sans-serif !important; font-weight:500 !important; font-size:0.875rem !important; color:#424242 !important; }
div[data-testid="stSelectbox"] > div > div { border-radius:0.75rem !important; border-color:#c8e6c9 !important; background:#fafffe !important; }
div[data-testid="stSelectbox"] > div > div:focus-within { border-color:#43a047 !important; box-shadow:0 0 0 3px rgba(67,160,71,0.15) !important; }
/* Giá trị đã chọn hiển thị đen đậm */
div[data-testid="stSelectbox"] [class*="singleValue"],
div[data-testid="stSelectbox"] [class*="placeholder"],
div[data-testid="stSelectbox"] > div > div > div,
div[data-testid="stSelectbox"] span,
div[data-testid="stSelectbox"] p {
    color: #111111 !important;
    font-weight: 600 !important;
    font-family: 'DM Sans', sans-serif !important;
}
div[data-testid="stSelectbox"] input { color:#111111 !important; }
div[data-testid="stSelectbox"] li { color:#1a2e1a !important; }
div[data-testid="stSelectbox"] li[aria-selected="true"] { background:#e8f5e9 !important; color:#1b5e20 !important; font-weight:600 !important; }

/* ─── Button ─── */
.stButton > button { background:linear-gradient(135deg,#1b5e20,#2e7d32) !important; color:white !important; border:none !important; border-radius:0.75rem !important; padding:0.6rem 2rem !important; font-family:'Syne',sans-serif !important; font-weight:600 !important; font-size:0.9rem !important; transition:all 0.2s !important; box-shadow:0 4px 12px rgba(27,94,32,0.3) !important; width:100%; }
.stButton > button:hover { background:linear-gradient(135deg,#1a6b35,#388e3c) !important; box-shadow:0 6px 18px rgba(27,94,32,0.4) !important; transform:translateY(-1px) !important; }

hr { border-color:rgba(0,0,0,0.06) !important; }
::-webkit-scrollbar { width:6px; height:6px; }
::-webkit-scrollbar-thumb { background:#c8e6c9; border-radius:3px; }
</style>
""", unsafe_allow_html=True)

# ─── Hero ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-section">
    <div class="hero-bg"></div>
    <div class="hero-img-overlay"></div>
    <div class="hero-gradient-overlay"></div>
    <div class="hero-dots"></div>
    <div class="hero-glow"></div>
    <div class="hero-content">
        <div class="hero-text">
            <div class="hero-badge">🌿 ESG Intelligence Platform</div>
            <h1 class="hero-title">Climate Compliance<br><span>Navigator</span></h1>
            <p class="hero-subtitle">Tra cứu tức thì các quy định môi trường, tạo checklist tuân thủ và cảnh báo rủi ro pháp lý cho doanh nghiệp xuất khẩu Việt Nam.</p>
            <div class="hero-stats">
                <div class="stat-item"><span class="stat-num">18+</span><span class="stat-label">Quy định ESG</span></div>
                <div class="stat-item"><span class="stat-num">3</span><span class="stat-label">Thị trường</span></div>
                <div class="stat-item"><span class="stat-num">2</span><span class="stat-label">Ngành hàng</span></div>
            </div>
        </div>
        <div class="hero-image-card">
            <img src="https://images.unsplash.com/photo-1448375240586-882707db888b?w=600&q=80" alt="Forest" />
            <div class="hero-image-card-label">🌱 Phát triển bền vững · ESG 2025</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ─── Search Card ──────────────────────────────────────────────────────────────
st.markdown('<div class="search-card"><p class="search-title">🔍 Tra cứu quy định tuân thủ ESG</p>', unsafe_allow_html=True)
col1, col2, col3 = st.columns([2, 2, 1])
with col1:
    industry = st.selectbox("Chọn ngành hàng", ["-- Chọn ngành --"] + INDUSTRIES, key="sel_industry")
with col2:
    market = st.selectbox("Chọn thị trường xuất khẩu", ["-- Chọn thị trường --"] + MARKETS, key="sel_market")
with col3:
    st.markdown("<br>", unsafe_allow_html=True)
    search_clicked = st.button("Tra cứu →", use_container_width=True, key="btn_search")
st.markdown('</div>', unsafe_allow_html=True)

# ─── Handle search ────────────────────────────────────────────────────────────
if search_clicked:
    if industry == "-- Chọn ngành --" or market == "-- Chọn thị trường --":
        st.warning("⚠️ Vui lòng chọn đầy đủ **Ngành hàng** và **Thị trường**.")
        st.session_state.search_done = False
    else:
        st.session_state.search_done = True
        st.session_state.result_industry = industry
        st.session_state.result_market = market
        ck_key = f"ck_{industry}_{market}"
        if ck_key not in st.session_state:
            st.session_state[ck_key] = {}

# ─── Results ──────────────────────────────────────────────────────────────────
if not st.session_state.search_done:
    st.markdown("""
    <div class="empty-state">
        <div style="font-size:3.5rem">🌱</div>
        <h3>Chọn ngành hàng và thị trường, sau đó ấn "Tra cứu →"</h3>
        <p style="font-size:0.875rem">Hệ thống tổng hợp quy định ESG, checklist tuân thủ và cảnh báo rủi ro cho doanh nghiệp của bạn.</p>
    </div>""", unsafe_allow_html=True)
else:
    res_ind = st.session_state.result_industry
    res_mkt = st.session_state.result_market
    data        = get_data(res_ind, res_mkt)
    regulations = data.get("regulations", [])
    checklist   = data.get("checklist", [])
    risk_alerts = data.get("risk_alerts", [])

    ck_key = f"ck_{res_ind}_{res_mkt}"
    if ck_key not in st.session_state:
        st.session_state[ck_key] = {}

    mc = {"EU": "#1565C0", "Mỹ": "#B71C1C", "Nhật": "#E65100"}.get(res_mkt, "#2e7d32")
    st.markdown(f"""
    <div style="display:flex;align-items:center;gap:0.75rem;margin-bottom:1.5rem;">
        <span style="font-family:Syne,sans-serif;font-size:1.1rem;font-weight:700;color:#1a2e1a;">Kết quả: {res_ind} → {res_mkt}</span>
        <span style="background:{mc}18;color:{mc};border:1px solid {mc}50;font-size:0.75rem;font-weight:600;padding:0.2rem 0.75rem;border-radius:1rem;">{res_mkt}</span>
    </div>""", unsafe_allow_html=True)

    col_left, col_right = st.columns([3, 2])

    with col_left:
        # Regulations
        st.markdown(f"""
        <div class="section-header">
            <div class="section-icon icon-reg">📋</div>
            <p class="section-title">Quy định ESG áp dụng</p>
            <span class="section-count">{len(regulations)} quy định</span>
        </div>""", unsafe_allow_html=True)

        sev_map = {
            "high":   ("Nghiêm trọng cao", "severity-high",   "high"),
            "medium": ("Trung bình",        "severity-medium", "medium"),
            "low":    ("Thấp",              "severity-low",    "low"),
        }
        for reg in regulations:
            sev = reg.get("severity", "medium")
            sev_lbl, sev_cls, card_cls = sev_map.get(sev, ("Trung bình", "severity-medium", "medium"))
            st.markdown(f"""
            <div class="reg-card {card_cls}">
                <div class="reg-header">
                    <p class="reg-name">{reg['name']}</p>
                    <span class="reg-code">{reg['code']}</span>
                </div>
                <p class="reg-desc">{reg['description']}</p>
                <div class="reg-footer">
                    <span class="reg-date">Hiệu lực: <strong>{reg['effective_date']}</strong></span>
                    <span class="severity-badge {sev_cls}">⚡ {sev_lbl}</span>
                </div>
            </div>""", unsafe_allow_html=True)

        # Checklist
        st.markdown("<br>", unsafe_allow_html=True)
        checked_count = sum(1 for i in range(len(checklist)) if st.session_state[ck_key].get(i, False))
        st.markdown(f"""
        <div class="section-header">
            <div class="section-icon icon-check">✅</div>
            <p class="section-title">Compliance Checklist</p>
            <span class="section-count">{checked_count}/{len(checklist)} hoàn thành</span>
        </div>""", unsafe_allow_html=True)

        priority_icons = {"Cao": "🔴", "Trung bình": "🟡", "Thấp": "🟢"}
        for i, item in enumerate(checklist):
            icon  = priority_icons.get(item['priority'], '⚪')
            label = f"{icon} **{item['task']}** — _{item['category']}_ ({item['priority']})"
            new_val = st.checkbox(label, value=st.session_state[ck_key].get(i, False), key=f"ck_{ck_key}_{i}")
            st.session_state[ck_key][i] = new_val

    with col_right:
        # Risk alerts
        red_count    = sum(1 for r in risk_alerts if r['level'] == 'red')
        yellow_count = sum(1 for r in risk_alerts if r['level'] == 'yellow')
        st.markdown(f"""
        <div class="section-header">
            <div class="section-icon icon-risk">⚠️</div>
            <p class="section-title">Cảnh báo rủi ro</p>
        </div>""", unsafe_allow_html=True)

        if red_count or yellow_count:
            st.markdown(f"""
            <div style="display:flex;gap:0.5rem;margin-bottom:0.7rem;flex-wrap:wrap;">
                <span style="background:#ffebee;color:#c62828;font-size:0.73rem;font-weight:600;padding:0.22rem 0.7rem;border-radius:1rem;">🔴 {red_count} Rủi ro cao</span>
                <span style="background:#fff8e1;color:#f57f17;font-size:0.73rem;font-weight:600;padding:0.22rem 0.7rem;border-radius:1rem;">🟡 {yellow_count} Cần lưu ý</span>
            </div>""", unsafe_allow_html=True)

        for alert in risk_alerts:
            icon       = "🔴" if alert['level'] == 'red' else "🟡"
            level_text = "RỦI RO CAO" if alert['level'] == 'red' else "CẦN LƯU Ý"
            st.markdown(f"""
            <div class="risk-alert {alert['level']}">
                <span class="risk-icon">{icon}</span>
                <div>
                    <div class="risk-level">{level_text}</div>
                    <p class="risk-text">{alert['message']}</p>
                </div>
            </div>""", unsafe_allow_html=True)

        # Summary card
        st.markdown("<br>", unsafe_allow_html=True)
        total_high  = sum(1 for r in regulations if r.get('severity') == 'high')
        checked_now = sum(1 for i in range(len(checklist)) if st.session_state[ck_key].get(i, False))
        total_tasks = len(checklist)
        pct         = int((checked_now / total_tasks) * 100) if total_tasks else 0

        if pct < 30:
            r_label, r_color, b_color = "⚠️ Cần cải thiện ngay", "#e53935", "#e53935"
        elif pct < 70:
            r_label, r_color, b_color = "🔶 Đang tiến hành", "#fb8c00", "linear-gradient(90deg,#fb8c00,#fdd835)"
        else:
            r_label, r_color, b_color = "✅ Sẵn sàng xuất khẩu", "#2e7d32", "linear-gradient(90deg,#43a047,#66bb6a)"

        st.markdown(f"""
        <div style="background:linear-gradient(135deg,#e8f5e9,#f1f8e9);border-radius:1rem;padding:1.2rem 1.3rem;border:1px solid #c8e6c9;">
            <p style="font-family:Syne,sans-serif;font-weight:700;font-size:0.92rem;color:#1b5e20;margin:0 0 0.75rem 0;">📊 Tóm tắt mức độ tuân thủ</p>
            <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:0.55rem;margin-bottom:0.7rem;">
                <div style="background:white;border-radius:0.6rem;padding:0.65rem;text-align:center;">
                    <div style="font-family:Syne,sans-serif;font-size:1.45rem;font-weight:800;color:#e53935;">{total_high}</div>
                    <div style="font-size:0.62rem;color:#757575;text-transform:uppercase;line-height:1.3;">Quy định<br>khẩn cấp</div>
                </div>
                <div style="background:white;border-radius:0.6rem;padding:0.65rem;text-align:center;">
                    <div style="font-family:Syne,sans-serif;font-size:1.45rem;font-weight:800;color:#1b5e20;">{checked_now}</div>
                    <div style="font-size:0.62rem;color:#757575;text-transform:uppercase;line-height:1.3;">Đã hoàn<br>thành</div>
                </div>
                <div style="background:white;border-radius:0.6rem;padding:0.65rem;text-align:center;">
                    <div style="font-family:Syne,sans-serif;font-size:1.45rem;font-weight:800;color:#424242;">{total_tasks - checked_now}</div>
                    <div style="font-size:0.62rem;color:#757575;text-transform:uppercase;line-height:1.3;">Còn lại<br>cần làm</div>
                </div>
            </div>
            <div style="background:white;border-radius:0.7rem;padding:0.75rem;">
                <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.4rem;">
                    <div style="font-size:0.77rem;color:#424242;font-weight:500;">Mức độ sẵn sàng xuất khẩu</div>
                    <div style="font-family:Syne,sans-serif;font-size:0.92rem;font-weight:700;color:{r_color};">{pct}%</div>
                </div>
                <div style="background:#e8f5e9;border-radius:0.5rem;height:10px;overflow:hidden;">
                    <div style="background:{b_color};width:{pct}%;height:100%;border-radius:0.5rem;"></div>
                </div>
                <div style="font-size:0.73rem;color:{r_color};font-weight:600;margin-top:0.4rem;">{r_label}</div>
            </div>
        </div>""", unsafe_allow_html=True)

# ─── Footer ───────────────────────────────────────────────────────────────────
st.markdown("<br><hr>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align:center;padding:1rem 0 0.5rem;">
    <p style="font-size:0.78rem;color:#9e9e9e;margin:0;">
        🌿 <strong style="color:#2e7d32;">Climate Compliance Navigator</strong> · MVP v5.0 ·
        Dữ liệu mang tính tham khảo, vui lòng tham vấn chuyên gia pháp lý ESG để có tư vấn chính thức.
    </p>
</div>""", unsafe_allow_html=True)

# ─── AI Chatbot State ─────────────────────────────────────────────────────────
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "chat_open" not in st.session_state:
    st.session_state.chat_open = False

# Lấy Gemini API key từ .streamlit/secrets.toml
GEMINI_API_KEY = st.secrets.get("GEMINI_API_KEY", "") if hasattr(st, "secrets") else ""

SYSTEM_PROMPT = """Bạn là trợ lý ESG chuyên nghiệp của Climate Compliance Navigator, hỗ trợ doanh nghiệp xuất khẩu Việt Nam.

Bạn có kiến thức sâu về:
- Quy định môi trường EU: CBAM, EUDR, ESRS, REACH
- Quy định Mỹ: UFLPA, FSMA, SEC Climate Disclosure
- Quy định Nhật: Food Sanitation Act, JAS, TCFD
- Các chứng nhận ESG: GRS, GOTS, ISO 14001, Rainforest Alliance
- Chiến lược và lộ trình ESG cho doanh nghiệp vừa và nhỏ

Luôn trả lời bằng tiếng Việt, ngắn gọn súc tích (tối đa 300 từ), dùng emoji phù hợp, và đưa ra lời khuyên thực tế có thể áp dụng ngay."""

def call_gemini(messages: list, api_key: str) -> str:
    """Gọi Google Gemini API và trả về nội dung trả lời."""
    import urllib.request, json

    # Chuyển đổi lịch sử chat sang định dạng Gemini
    # Gemini dùng "user" / "model" thay vì "user" / "assistant"
    contents = []
    # Thêm system prompt vào tin nhắn đầu tiên của user
    for i, msg in enumerate(messages):
        role = "user" if msg["role"] == "user" else "model"
        text = msg["content"]
        # Gắn system prompt vào tin nhắn user đầu tiên
        if i == 0 and role == "user":
            text = SYSTEM_PROMPT + "\n\n---\n\n" + text
        contents.append({
            "role": role,
            "parts": [{"text": text}]
        })

    payload = {
        "contents": contents,
        "generationConfig": {
            "maxOutputTokens": 600,
            "temperature": 0.7,
        }
    }
    data = json.dumps(payload).encode("utf-8")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={api_key}"
    req = urllib.request.Request(url, data=data,
                                  headers={"Content-Type": "application/json"},
                                  method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            result = json.loads(resp.read().decode())
            return result["candidates"][0]["content"]["parts"][0]["text"]
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        try:
            err_msg = json.loads(body).get("error", {}).get("message", body[:120])
        except Exception:
            err_msg = body[:120]
        return f"❌ Lỗi Gemini API ({e.code}): {err_msg}"
    except Exception as e:
        return f"❌ Lỗi kết nối: {str(e)[:120]}"

# ─── Floating Chat UI ─────────────────────────────────────────────────────────
# Nút bong bóng và form nhập liệu dùng Streamlit native để tránh lỗi JS/iframe
st.markdown("""
<style>
/* Floating button area */
.chat-fab-area {
    position: fixed; bottom: 24px; right: 24px;
    z-index: 1000;
}
/* Chat window */
.chat-popup {
    position: fixed; bottom: 96px; right: 24px;
    width: 370px;
    background: white; border-radius: 1.4rem;
    box-shadow: 0 20px 60px rgba(0,0,0,0.18), 0 4px 16px rgba(27,94,32,0.12);
    border: 1px solid #c8e6c9;
    z-index: 999;
    overflow: hidden;
    font-family: 'DM Sans', sans-serif;
}
.chat-popup-header {
    background: linear-gradient(135deg, #1b5e20, #2e7d32);
    padding: .9rem 1.1rem;
    display: flex; align-items: center; gap: .7rem;
}
.chat-popup-av {
    width: 38px; height: 38px; border-radius: 50%;
    background: rgba(255,255,255,0.18);
    display: flex; align-items: center; justify-content: center;
    font-size: 1.15rem; flex-shrink: 0;
}
.chat-popup-title { color: white; font-family: 'Syne',sans-serif; font-size: .9rem; font-weight: 700; }
.chat-popup-sub { color: rgba(255,255,255,0.65); font-size: .68rem; margin-top:1px; }
.chat-online { width:7px; height:7px; background:#7ddc9e; border-radius:50%; display:inline-block; margin-right:4px; }
.chat-messages-area {
    height: 300px; overflow-y: auto;
    padding: .85rem; display: flex; flex-direction: column; gap: .55rem;
    background: #f8fdf9;
}
.chat-messages-area::-webkit-scrollbar { width: 4px; }
.chat-messages-area::-webkit-scrollbar-thumb { background: #c8e6c9; border-radius: 2px; }
.chat-msg-bot { display:flex; align-items:flex-end; gap:.4rem; }
.chat-msg-user { display:flex; align-items:flex-end; gap:.4rem; flex-direction:row-reverse; }
.chat-av { width:26px; height:26px; border-radius:50%; background:#e8f5e9; display:flex; align-items:center; justify-content:center; font-size:.78rem; flex-shrink:0; }
.chat-bubble-bot { max-width:82%; padding:.55rem .8rem; background:white; border:1px solid #e0f0e0; color:#1b3a1f; border-radius:.3rem 1rem 1rem 1rem; box-shadow:0 1px 4px rgba(0,0,0,.06); font-size:.8rem; line-height:1.55; word-break:break-word; }
.chat-bubble-user { max-width:82%; padding:.55rem .8rem; background:linear-gradient(135deg,#2e7d32,#43a047); color:white; border-radius:1rem .3rem 1rem 1rem; font-size:.8rem; line-height:1.55; word-break:break-word; }
/* Override streamlit input inside popup */
.chat-input-wrap { border-top: 1px solid #e8f5e9; padding: .6rem; background: white; }
.chat-input-wrap div[data-testid="stTextInput"] input {
    border-radius: 1.4rem !important;
    border-color: #c8e6c9 !important;
    font-size: .82rem !important;
    padding: .45rem 1rem !important;
    color: #111 !important;
    background: #fafffe !important;
}
.chat-input-wrap div[data-testid="stTextInput"] input:focus {
    border-color: #43a047 !important;
    box-shadow: 0 0 0 3px rgba(67,160,71,0.13) !important;
}
/* FAB button */
div[data-testid="stButton"].fab-btn > button {
    width: 58px !important; height: 58px !important;
    border-radius: 50% !important;
    background: linear-gradient(135deg,#1b5e20,#43a047) !important;
    font-size: 1.5rem !important;
    padding: 0 !important;
    border: 3px solid rgba(255,255,255,0.3) !important;
    box-shadow: 0 6px 22px rgba(27,94,32,0.5) !important;
    transition: transform .2s, box-shadow .2s !important;
    min-width: unset !important;
}
div[data-testid="stButton"].fab-btn > button:hover {
    transform: scale(1.1) !important;
    box-shadow: 0 10px 30px rgba(27,94,32,0.6) !important;
}
/* Send button */
div[data-testid="stButton"].send-btn > button {
    border-radius: 50% !important;
    width: 36px !important; height: 36px !important;
    background: linear-gradient(135deg,#1b5e20,#43a047) !important;
    padding: 0 !important;
    font-size: .85rem !important;
    min-width: unset !important;
    box-shadow: 0 3px 10px rgba(27,94,32,0.3) !important;
}
/* Close button */
div[data-testid="stButton"].close-btn > button {
    background: rgba(255,255,255,0.15) !important;
    color: white !important;
    border-radius: 50% !important;
    width: 28px !important; height: 28px !important;
    padding: 0 !important; font-size: .85rem !important;
    min-width: unset !important; border: none !important;
    box-shadow: none !important;
}
</style>
""", unsafe_allow_html=True)

# Chỉ show cửa sổ chat khi đang mở
if st.session_state.chat_open:
    # Render cửa sổ chat
    st.markdown("""
    <div class="chat-popup">
      <div class="chat-popup-header">
        <div class="chat-popup-av">🤖</div>
        <div>
          <div class="chat-popup-title">Trợ lý ESG Navigator</div>
          <div class="chat-popup-sub"><span class="chat-online"></span>AI · Hỗ trợ quy định & ESG</div>
        </div>
      </div>
      <div class="chat-messages-area" id="chat-scroll">
    """, unsafe_allow_html=True)

    # Tin nhắn chào mặc định
    if not st.session_state.chat_history:
        st.markdown("""
        <div class="chat-msg-bot">
          <div class="chat-av">🤖</div>
          <div class="chat-bubble-bot">Xin chào! 👋 Tôi là <b>Trợ lý ESG AI</b>.<br><br>Tôi có thể giúp bạn về:<br>📋 CBAM · EUDR · UFLPA · FSMA<br>✅ Checklist & hồ sơ tuân thủ<br>⚠️ Phân tích rủi ro xuất khẩu<br>💰 Chi phí & chiến lược ESG<br><br>Bạn muốn hỏi điều gì? 😊</div>
        </div>
        """, unsafe_allow_html=True)

    # Hiển thị lịch sử
    for msg in st.session_state.chat_history:
        if msg["role"] == "user":
            safe = msg["content"].replace("<", "&lt;").replace(">", "&gt;")
            st.markdown(f'<div class="chat-msg-user"><div class="chat-bubble-user">{safe}</div><div class="chat-av">🏢</div></div>', unsafe_allow_html=True)
        else:
            safe = msg["content"].replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br>")
            st.markdown(f'<div class="chat-msg-bot"><div class="chat-av">🤖</div><div class="chat-bubble-bot">{safe}</div></div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)  # close chat-messages-area

    # Input row
    st.markdown('<div class="chat-input-wrap">', unsafe_allow_html=True)
    col_inp, col_send, col_close = st.columns([6, 1, 1])
    with col_inp:
        user_input = st.text_input("", placeholder="Nhập câu hỏi ESG...", key="chat_input_field", label_visibility="collapsed")
    with col_send:
        send_btn = st.button("➤", key="chat_send", help="Gửi")
    with col_close:
        close_btn = st.button("✕", key="chat_close", help="Đóng")
    st.markdown('</div></div>', unsafe_allow_html=True)  # close wrap + popup

    # Xử lý đóng cửa sổ
    if close_btn:
        st.session_state.chat_open = False
        st.rerun()

    # Xử lý gửi tin nhắn
    if (send_btn or user_input) and user_input.strip():
        if not GEMINI_API_KEY:
            st.error("⚠️ Chưa có API key. Vui lòng thêm **GEMINI_API_KEY** vào file `.streamlit/secrets.toml`")
        else:
            user_msg = user_input.strip()
            # Thêm context nếu đang tra cứu
            context_note = ""
            if st.session_state.search_done:
                context_note = f"\n\n[Người dùng đang tra cứu: {st.session_state.result_industry} → {st.session_state.result_market}]"

            st.session_state.chat_history.append({"role": "user", "content": user_msg + context_note})

            # Gọi Gemini API
            with st.spinner("🤖 Đang trả lời..."):
                api_messages = [{"role": m["role"], "content": m["content"]} for m in st.session_state.chat_history]
                reply = call_gemini(api_messages, GEMINI_API_KEY)

            st.session_state.chat_history.append({"role": "assistant", "content": reply})
            st.rerun()

# Nút bong bóng FAB (luôn hiện)
st.markdown('<div style="position:fixed;bottom:24px;right:24px;z-index:1001;">', unsafe_allow_html=True)
fab_col = st.columns([1])[0]
with fab_col:
    if st.button("🌿", key="chat_fab", help="Mở trợ lý ESG AI"):
        st.session_state.chat_open = not st.session_state.chat_open
        st.rerun()
st.markdown('</div>', unsafe_allow_html=True)

# ─── components placeholder (không dùng nữa, giữ lại để không lỗi import) ────
components.html("""<div></div>""", height=0, scrolling=False)

# ─── BỎ QUA phần JS chatbot cũ bên dưới ─────────────────────────────────────
if False:
    components.html("""
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
*{box-sizing:border-box;margin:0;padding:0;}
body{font-family:'DM Sans',sans-serif;background:transparent;}

#fab{
  position:fixed;bottom:24px;right:24px;
  width:58px;height:58px;border-radius:50%;
  background:linear-gradient(135deg,#1b5e20,#43a047);
  display:flex;align-items:center;justify-content:center;
  font-size:1.5rem;cursor:pointer;
  box-shadow:0 6px 22px rgba(27,94,32,0.5);
  border:3px solid rgba(255,255,255,0.3);
  z-index:9999;
  transition:transform .25s cubic-bezier(.34,1.56,.64,1),box-shadow .2s;
  user-select:none;
}
#fab:hover{transform:scale(1.12);box-shadow:0 10px 30px rgba(27,94,32,0.6);}
#badge{
  position:absolute;top:-3px;right:-3px;
  width:18px;height:18px;border-radius:50%;
  background:#e53935;border:2px solid white;
  display:flex;align-items:center;justify-content:center;
  font-size:0.58rem;font-weight:700;color:white;
}

#win{
  position:fixed;bottom:96px;right:24px;
  width:350px;height:495px;
  background:white;border-radius:1.3rem;
  box-shadow:0 20px 60px rgba(0,0,0,0.18),0 4px 16px rgba(27,94,32,0.12);
  border:1px solid #c8e6c9;
  display:none;flex-direction:column;
  z-index:9998;overflow:hidden;
}
#win.open{display:flex;animation:up .28s cubic-bezier(.34,1.56,.64,1);}
@keyframes up{from{opacity:0;transform:translateY(18px) scale(0.95);}to{opacity:1;transform:none;}}

#hdr{
  background:linear-gradient(135deg,#1b5e20,#2e7d32);
  padding:.9rem 1rem;display:flex;align-items:center;gap:.7rem;flex-shrink:0;
}
#hdr-av{width:38px;height:38px;border-radius:50%;background:rgba(255,255,255,0.18);display:flex;align-items:center;justify-content:center;font-size:1.15rem;flex-shrink:0;}
#hdr-name{color:white;font-family:'Syne',sans-serif;font-size:.9rem;font-weight:700;}
#hdr-sub{color:rgba(255,255,255,0.65);font-size:.68rem;margin-top:1px;}
.dot{width:7px;height:7px;background:#7ddc9e;border-radius:50%;display:inline-block;margin-right:4px;}
#hdr-x{margin-left:auto;cursor:pointer;color:rgba(255,255,255,0.7);font-size:1.2rem;width:28px;height:28px;border-radius:50%;display:flex;align-items:center;justify-content:center;transition:background .15s;}
#hdr-x:hover{background:rgba(255,255,255,0.18);color:white;}

#msgs{flex:1;overflow-y:auto;padding:.85rem;display:flex;flex-direction:column;gap:.55rem;background:#f8fdf9;}
#msgs::-webkit-scrollbar{width:4px;}
#msgs::-webkit-scrollbar-thumb{background:#c8e6c9;border-radius:2px;}

.m{display:flex;align-items:flex-end;gap:.4rem;}
.mu{flex-direction:row-reverse;}
.av{width:26px;height:26px;border-radius:50%;background:#e8f5e9;display:flex;align-items:center;justify-content:center;font-size:.78rem;flex-shrink:0;}
.b{max-width:80%;padding:.55rem .8rem;border-radius:1rem;font-size:.8rem;line-height:1.5;word-break:break-word;}
.bb{background:white;border:1px solid #e0f0e0;color:#1b3a1f;border-radius:.3rem 1rem 1rem 1rem;box-shadow:0 1px 4px rgba(0,0,0,0.06);}
.bu{background:linear-gradient(135deg,#2e7d32,#43a047);color:white;border-radius:1rem .3rem 1rem 1rem;}

#typing{display:none;align-items:flex-end;gap:.4rem;}
.dots{background:white;border:1px solid #e0f0e0;border-radius:.3rem 1rem 1rem 1rem;padding:.5rem .75rem;display:flex;gap:4px;align-items:center;}
.dots span{width:6px;height:6px;border-radius:50%;background:#81c784;display:block;animation:bo 1.1s infinite;}
.dots span:nth-child(2){animation-delay:.18s;}
.dots span:nth-child(3){animation-delay:.36s;}
@keyframes bo{0%,60%,100%{transform:translateY(0);}30%{transform:translateY(-5px);}}

#inp-row{padding:.65rem;border-top:1px solid #e8f5e9;display:flex;gap:.45rem;align-items:center;background:white;flex-shrink:0;}
#inp{flex:1;border:1.5px solid #c8e6c9;border-radius:1.4rem;padding:.5rem .9rem;font-family:'DM Sans',sans-serif;font-size:.8rem;color:#111;outline:none;transition:border-color .15s,box-shadow .15s;resize:none;line-height:1.45;min-height:36px;max-height:80px;background:#fafffe;}
#inp:focus{border-color:#43a047;box-shadow:0 0 0 3px rgba(67,160,71,0.13);}
#inp::placeholder{color:#aaa;}
#snd{width:36px;height:36px;border-radius:50%;background:linear-gradient(135deg,#1b5e20,#43a047);border:none;cursor:pointer;flex-shrink:0;display:flex;align-items:center;justify-content:center;box-shadow:0 3px 10px rgba(27,94,32,0.3);transition:transform .15s;}
#snd:hover{transform:scale(1.1);}
#snd svg{width:16px;height:16px;fill:white;}
</style>
</head>
<body>

<div id="fab" onclick="toggle()">🌿<div id="badge">1</div></div>

<div id="win">
  <div id="hdr">
    <div id="hdr-av">🤖</div>
    <div>
      <div id="hdr-name">Trợ lý ESG Navigator</div>
      <div id="hdr-sub"><span class="dot"></span>Trực tuyến · Hỗ trợ quy định & ESG</div>
    </div>
    <div id="hdr-x" onclick="toggle()">✕</div>
  </div>
  <div id="msgs">
    <div class="m">
      <div class="av">🤖</div>
      <div class="b bb">Xin chào! 👋 Tôi là <b>Trợ lý ESG Navigator</b>.<br><br>Tôi có thể giúp bạn về:<br>📋 CBAM · EUDR · UFLPA · FSMA<br>✅ Checklist & hồ sơ tuân thủ<br>⚠️ Phân tích rủi ro xuất khẩu<br>💰 Chi phí & chiến lược ESG<br><br>Bạn muốn hỏi điều gì? 😊</div>
    </div>
    <div id="typing">
      <div class="av">🤖</div>
      <div class="dots"><span></span><span></span><span></span></div>
    </div>
  </div>
  <div id="inp-row">
    <textarea id="inp" placeholder="Hỏi về CBAM, EUDR, checklist..." rows="1"></textarea>
    <button id="snd" onclick="send()"><svg viewBox="0 0 24 24"><path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/></svg></button>
  </div>
</div>

<script>
var open=false;
function toggle(){
  open=!open;
  document.getElementById('win').classList.toggle('open',open);
  if(open){document.getElementById('badge').style.display='none';scrollBot();document.getElementById('inp').focus();}
}
function scrollBot(){var m=document.getElementById('msgs');setTimeout(function(){m.scrollTop=m.scrollHeight;},60);}

var KB=[
  [["cbam","carbon","phát thải"],
    "<b>CBAM – Carbon Border Adjustment Mechanism</b><br><br>📅 2023–2025: Chỉ báo cáo, chưa thu phí<br>💰 Từ 01/01/2026: Áp thuế chính thức<br>🏭 Xi măng · Thép · Nhôm · Phân bón · Điện<br>🧮 CO₂ nhúng (tấn) × Giá EU ETS (€/tấn)<br><br><b>Cần làm ngay:</b> Đăng ký CBAM Registry · Tính Scope 1&2 · Thu chứng nhận nhà máy 🌿"],
  [["eudr","phá rừng","deforestation","gps"],
    "<b>EUDR – EU Deforestation Regulation</b><br><br>Hiệu lực 30/12/2025 cho: Cà phê · Cao su · Đậu nành · Dầu cọ · Ca cao · Gỗ<br><br>✅ Không phá rừng sau 31/12/2020<br>📍 Cần GPS polygon từng lô đất<br>🔍 Nộp Due Diligence Statement<br><br>🚫 Vi phạm → từ chối tại cảng EU + phạt 4% doanh thu/năm 🌱"],
  [["uflpa","tân cương","xinjiang","lao động"],
    "<b>UFLPA – Uyghur Forced Labor Prevention Act</b><br><br>⚠️ Hàng liên quan Tân Cương <b>mặc định</b> là lao động cưỡng bức.<br><br>🗺️ Lập bản đồ chuỗi cung ứng (Tier 1,2,3)<br>📋 UFLPA Due Diligence Plan<br>🔍 Kiểm tra Entity List thường xuyên<br>📄 Lưu: Invoice · Mill Certs · BOM<br><br>Vi phạm → CBP giữ hàng không thời hạn 📝"],
  [["esg","báo cáo","esrs","gri","tcfd"],
    "<b>Báo cáo ESG – Chuẩn Quốc Tế</b><br><br>• ESRS (EU) – Bắt buộc từ 2024–2026<br>• TCFD – Nhật, Anh, Singapore<br>• GRI – Tự nguyện, toàn cầu<br><br><b>Lộ trình SME Việt Nam:</b><br>1️⃣ GRI Standards<br>2️⃣ Đo Carbon Footprint (Scope 1,2,3)<br>3️⃣ Báo cáo bền vững hàng năm<br>4️⃣ Tiến tới ESRS khi xuất EU 🌿"],
  [["chi phí","tiền","bao nhiêu","ngân sách"],
    "<b>Chi phí tuân thủ ESG – Ước tính SME</b><br><br>Kiểm toán chuỗi cung ứng: $5,000–15,000/năm<br>Chứng nhận GRS/GOTS: $2,000–8,000/năm<br>Phần mềm đo carbon: $500–3,000/năm<br>Tư vấn ESG roadmap: $3,000–20,000<br><br>💡 ROI: DN ESG tốt được cộng <b>5–20% giá bán</b> từ nhà mua hàng quốc tế 💰"],
  [["checklist","hồ sơ","cần làm","chuẩn bị"],
    "<b>Compliance Checklist</b><br><br>Tra cứu ngành & thị trường ở phần tìm kiếm phía trên, sau đó tích vào từng đầu mục.<br><br>🔴 Ưu tiên mục <b>Cao</b> trước – ảnh hưởng trực tiếp đến thông quan.<br><br>Thanh tiến độ bên phải cập nhật tự động ✅"],
  [["xin chào","hello","chào","hi","giúp"],
    "Xin chào! 👋 Tôi là <b>Trợ lý ESG Navigator</b>.<br><br>Tôi có thể giúp về:<br>📋 CBAM · EUDR · UFLPA · FSMA<br>✅ Checklist & hồ sơ tuân thủ<br>⚠️ Phân tích rủi ro xuất khẩu<br>💰 Chi phí & chiến lược ESG<br><br>Bạn muốn hỏi điều gì? 😊"],
];

function reply(text){
  var t=text.toLowerCase();
  for(var i=0;i<KB.length;i++){
    for(var j=0;j<KB[i][0].length;j++){
      if(t.indexOf(KB[i][0][j])!==-1) return KB[i][1];
    }
  }
  return "Cảm ơn bạn! Tôi có thể tư vấn về:<br>🔹 CBAM · EUDR · UFLPA<br>🔹 Chi phí & chứng nhận ESG<br>🔹 Báo cáo bền vững<br>🔹 Checklist xuất khẩu<br><br>Hãy đặt câu hỏi cụ thể hơn nhé! 🌿";
}

function addMsg(content,role){
  var msgs=document.getElementById('msgs');
  var typing=document.getElementById('typing');
  var d=document.createElement('div');
  d.className='m'+(role==='user'?' mu':'');
  if(role==='user'){
    var s=content.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
    d.innerHTML='<div class="b bu">'+s+'</div><div class="av">🏢</div>';
  } else {
    d.innerHTML='<div class="av">🤖</div><div class="b bb">'+content+'</div>';
  }
  msgs.insertBefore(d,typing);
  scrollBot();
}

function send(){
  var inp=document.getElementById('inp');
  var text=inp.value.trim();
  if(!text) return;
  addMsg(text,'user');
  inp.value='';inp.style.height='auto';
  var typing=document.getElementById('typing');
  typing.style.display='flex';scrollBot();
  setTimeout(function(){
    typing.style.display='none';
    addMsg(reply(text),'bot');
  },700+Math.random()*500);
}

document.getElementById('inp').addEventListener('keydown',function(e){
  if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();send();}
});
document.getElementById('inp').addEventListener('input',function(){
  this.style.height='auto';
  this.style.height=Math.min(this.scrollHeight,80)+'px';
});
scrollBot();
</script>
</body>
</html>
""", height=0, scrolling=False)

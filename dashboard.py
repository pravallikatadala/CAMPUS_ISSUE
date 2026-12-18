import json
import os
from html import escape

import altair as alt
import pandas as pd
import streamlit as st

DATA_FILE = "issues.json"
CATEGORIES = ["Facilities", "Tech", "Crowding", "Info"]
SEVERITIES = ["Low", "Medium", "High"]
CAT_COLORS = {"Facilities": "#2563eb", "Tech": "#7c3aed", "Crowding": "#0d9488", "Info": "#64748b"}
SEV_COLORS = {"Low": "#16a34a", "Medium": "#d97706", "High": "#dc2626"}
CAT_ICONS = {"Facilities": "🏢", "Tech": "💻", "Crowding": "👥", "Info": "ℹ️"}

SAMPLE_ISSUES = [
    {"id": 1, "category": "Tech", "location": "Block A - Room 204",
     "description": "Projector HDMI port loose during lectures", "severity": "High", "status": "Open"},
    {"id": 2, "category": "Crowding", "location": "Main Cafeteria",
     "description": "Long queues and limited seating between 1:00 PM - 2:00 PM",
     "severity": "Medium", "status": "Open"},
    {"id": 3, "category": "Facilities", "location": "Library 2nd Floor",
     "description": "Two power sockets near study tables not working",
     "severity": "Low", "status": "Resolved"},
]


# ---------- Data ----------
def load_issues():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return [dict(i) for i in SAMPLE_ISSUES]


def save_issues(issues_list):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(issues_list, f, indent=2)


# ---------- Page setup and styling ----------
st.set_page_config(page_title="Campus Issue Tracker", page_icon="🏫", layout="wide")

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@600;700&display=swap');
    html, body, [class*="css"] {font-family: 'Inter', sans-serif;}
    .block-container {padding-top: 1.6rem; max-width: 1150px;}

    .hero {background: linear-gradient(135deg, #1e3a8a 0%, #2563eb 55%, #0d9488 100%);
           padding: 34px 38px; border-radius: 20px; color: #ffffff; margin-bottom: 22px;
           box-shadow: 0 14px 34px rgba(37,99,235,.28);}
    .hero .tag {display: inline-block; background: rgba(255,255,255,.18); padding: 5px 14px;
                border-radius: 20px; font-size: 12px; letter-spacing: 2px; font-weight: 600;}
    .hero h1 {color: #ffffff; margin: 14px 0 6px 0; font-size: 2.6rem; padding: 0;
              font-family: 'Space Grotesk', sans-serif;}
    .hero p {margin: 0; color: #e3edff; font-size: 1.05rem;}
    .chips {margin-top: 18px;}
    .chip {display: inline-block; background: rgba(255,255,255,.16); border: 1px solid rgba(255,255,255,.3);
           padding: 6px 14px; border-radius: 20px; font-size: .85rem; margin: 0 8px 6px 0; color: #ffffff;}

    .kpi {background: #ffffff; border: 1px solid #dbe3ef; border-top: 5px solid var(--c);
          border-radius: 16px; padding: 18px 20px; box-shadow: 0 6px 18px rgba(18,32,58,.08);
          transition: transform .2s, box-shadow .2s;}
    .kpi:hover {transform: translateY(-4px); box-shadow: 0 12px 26px rgba(18,32,58,.14);}
    .kpi .ic {font-size: 1.6rem;}
    .kpi .n {font-size: 2.2rem; font-weight: 700; color: #12203a; line-height: 1.1;
             font-family: 'Space Grotesk', sans-serif;}
    .kpi .l {color: #52637c; font-size: .86rem; margin-top: 2px;}

    .alert {background: #fef2f2; border: 1px solid #fecaca; color: #991b1b; border-radius: 12px;
            padding: 12px 16px; margin: 18px 0 4px 0; font-weight: 500;}
    .allgood {background: #f0fdf4; border: 1px solid #bbf7d0; color: #166534; border-radius: 12px;
              padding: 12px 16px; margin: 18px 0 4px 0; font-weight: 500;}

    .card {background: #ffffff; border: 1px solid #dbe3ef; border-left: 6px solid var(--c);
           border-radius: 14px; padding: 14px 18px; margin-top: 10px; color: #12203a;
           box-shadow: 0 4px 14px rgba(18,32,58,.07);}
    .card .top {display: flex; gap: 8px; align-items: center; margin-bottom: 8px; flex-wrap: wrap;}
    .card .id {font-weight: 700; color: #52637c;}
    .card .desc {font-size: 1rem; font-weight: 500; margin-bottom: 8px;}
    .card .meta {color: #52637c; font-size: .86rem;}
    .pill {padding: 3px 11px; border-radius: 20px; font-size: .76rem; font-weight: 600;}
    .High {background: #fee2e2; color: #991b1b;}
    .Medium {background: #fef3c7; color: #92400e;}
    .Low {background: #dcfce7; color: #166534;}
    .Open {background: #ffedd5; color: #9a3412;}
    .Resolved {background: #dcfce7; color: #166534;}

    .stTabs [data-baseweb="tab"] {font-weight: 600; font-size: 1rem; padding: 10px 18px;}
    </style>
    """,
    unsafe_allow_html=True,
)

if "flash" in st.session_state:
    st.toast(st.session_state.pop("flash"), icon="✅")

issues = load_issues()

total = len(issues)
open_count = sum(1 for i in issues if i["status"] == "Open")
resolved_count = sum(1 for i in issues if i["status"] == "Resolved")
high_open = sum(1 for i in issues if i["severity"] == "High" and i["status"] == "Open")
rate = round(resolved_count / total * 100) if total else 0

# ---------- Hero ----------
st.markdown(
    f"""
    <div class="hero">
        <span class="tag">IPS PROJECT &middot; MODULE 1</span>
        <h1>🏫 Campus Issue Tracker</h1>
        <p>Spot it, report it, track it. One place to log campus problems and watch them get resolved.</p>
        <div class="chips">
            <span class="chip">📋 {total} observations</span>
            <span class="chip">✅ {rate}% resolved</span>
            <span class="chip">🔥 {high_open} urgent</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- KPI cards ----------
kpis = [
    ("📋", "Total Observations", total, "#2563eb"),
    ("⏳", "Open Issues", open_count, "#d97706"),
    ("✅", "Resolved Issues", resolved_count, "#16a34a"),
    ("🔥", "High-Severity Open", high_open, "#dc2626"),
]
for col, (icon, label, value, color) in zip(st.columns(4), kpis):
    col.markdown(
        f'<div class="kpi" style="--c:{color}"><div class="ic">{icon}</div>'
        f'<div class="n">{value}</div><div class="l">{label}</div></div>',
        unsafe_allow_html=True,
    )

if high_open:
    st.markdown(
        f'<div class="alert">⚠️ {high_open} high-severity issue(s) still open and need attention.</div>',
        unsafe_allow_html=True,
    )
elif total:
    st.markdown('<div class="allgood">🎉 No urgent issues right now. Great work!</div>',
                unsafe_allow_html=True)

st.write("")
tab_overview, tab_issues, tab_report = st.tabs(["📊 Overview", "📋 All Issues", "➕ Report Issue"])


# ---------- Charts ----------
def colored_bar(counts, colors):
    df = pd.DataFrame({"Name": list(counts.keys()), "Issues": list(counts.values())})
    return (
        alt.Chart(df)
        .mark_bar(cornerRadiusEnd=8, size=26)
        .encode(
            x=alt.X("Issues:Q", axis=alt.Axis(tickMinStep=1), title=None),
            y=alt.Y("Name:N", sort=None, title=None),
            color=alt.Color(
                "Name:N",
                scale=alt.Scale(domain=list(colors.keys()), range=list(colors.values())),
                legend=None,
            ),
            tooltip=["Name", "Issues"],
        )
        .properties(height=190)
    )


def donut(resolved, open_n):
    df = pd.DataFrame({"Status": ["Resolved", "Open"], "Count": [resolved, open_n]})
    return (
        alt.Chart(df)
        .mark_arc(innerRadius=62, outerRadius=95)
        .encode(
            theta="Count:Q",
            color=alt.Color(
                "Status:N",
                scale=alt.Scale(domain=["Resolved", "Open"], range=["#16a34a", "#f97316"]),
                legend=alt.Legend(orient="bottom", title=None),
            ),
            tooltip=["Status", "Count"],
        )
        .properties(height=240)
    )


with tab_overview:
    if not issues:
        st.info("No data yet. Report your first issue from the next tab.")
    else:
        c1, c2, c3 = st.columns(3)
        with c1:
            st.subheader("Resolution Rate")
            st.altair_chart(donut(resolved_count, open_count), use_container_width=True)
            st.progress(rate / 100)
            st.caption(f"{rate}% of issues resolved")
        with c2:
            st.subheader("By Category")
            cat_counts = {c: 0 for c in CATEGORIES}
            for i in issues:
                cat_counts[i["category"]] = cat_counts.get(i["category"], 0) + 1
            st.altair_chart(colored_bar(cat_counts, CAT_COLORS), use_container_width=True)
        with c3:
            st.subheader("By Severity")
            sev_counts = {s: 0 for s in SEVERITIES}
            for i in issues:
                sev_counts[i["severity"]] = sev_counts.get(i["severity"], 0) + 1
            st.altair_chart(colored_bar(sev_counts, SEV_COLORS), use_container_width=True)

# ---------- All issues (cards) ----------
with tab_issues:
    f1, f2, f3 = st.columns([1, 1, 2])
    status_filter = f1.selectbox("Filter by Status", ["All", "Open", "Resolved"])
    category_filter = f2.selectbox("Filter by Category", ["All"] + CATEGORIES)
    search_text = f3.text_input("Search location or description").strip().lower()

    filtered_issues = [
        i for i in issues
        if (status_filter == "All" or i["status"] == status_filter)
        and (category_filter == "All" or i["category"] == category_filter)
        and (not search_text or search_text in (i["location"] + " " + i["description"]).lower())
    ]
    filtered_issues = sorted(filtered_issues, key=lambda x: x["id"], reverse=True)

    if not filtered_issues:
        st.info("No issues match these filters.")
    else:
        st.caption(f"Showing {len(filtered_issues)} of {total} issues")
        left, right = st.columns(2)
        for idx, i in enumerate(filtered_issues):
            with (left if idx % 2 == 0 else right):
                st.markdown(
                    f"""
                    <div class="card" style="--c:{SEV_COLORS.get(i['severity'], '#64748b')}">
                        <div class="top">
                            <span class="id">#{i['id']}</span>
                            <span class="pill {escape(i['severity'])}">{escape(i['severity'])}</span>
                            <span class="pill {escape(i['status'])}">{escape(i['status'])}</span>
                        </div>
                        <div class="desc">{escape(i['description'])}</div>
                        <div class="meta">📍 {escape(i['location'])} &nbsp;&middot;&nbsp;
                            {CAT_ICONS.get(i['category'], '')} {escape(i['category'])}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                if i["status"] == "Open":
                    if st.button("✔ Mark as Resolved", key=f"res_{i['id']}"):
                        for item in issues:
                            if item["id"] == i["id"]:
                                item["status"] = "Resolved"
                        save_issues(issues)
                        st.session_state["flash"] = f"Issue #{i['id']} marked as Resolved!"
                        st.rerun()

        table = pd.DataFrame(filtered_issues).rename(columns=str.title)
        st.write("")
        st.download_button(
            "⬇ Download as CSV",
            table.to_csv(index=False).encode("utf-8"),
            file_name="campus_issues.csv",
            mime="text/csv",
        )

# ---------- Report a new issue ----------
with tab_report:
    st.subheader("Report New Issue")
    with st.form("new_issue_form", clear_on_submit=True):
        r1, r2 = st.columns(2)
        category = r1.selectbox("Category", CATEGORIES)
        severity = r2.selectbox("Severity", SEVERITIES, index=1)
        location = st.text_input("Location (e.g., Lab 3, Hostel Block)")
        description = st.text_area("Problem Description")
        submitted = st.form_submit_button("Add Observation", type="primary")

        if submitted:
            if location.strip() and description.strip():
                new_id = max((i["id"] for i in issues), default=0) + 1
                issues.append({
                    "id": new_id,
                    "category": category,
                    "location": location.strip(),
                    "description": description.strip(),
                    "severity": severity,
                    "status": "Open",
                })
                save_issues(issues)
                st.session_state["flash"] = f"Issue #{new_id} added!"
                st.rerun()
            else:
                st.warning("Please enter both location and description.")
import streamlit as st
import json, os
from datetime import datetime

st.set_page_config(page_title="RANK RATH Career Institute | Notice Board", page_icon="📢", layout="wide")

if "is_admin" not in st.session_state:
    st.session_state.is_admin = False

st.markdown("""
<style>
#MainMenu, footer, header {visibility: hidden;}
.stApp { background-color: #f9fced !important; color: #111827 !important; }
[data-testid="stSidebar"] { background-color: #eef7c8 !important; border-right: 2px solid #a3e635; }
h1, h2, h3, h4, p, span, label, div, [data-testid="stSidebarNav"] span { color: #111827 !important; }
div[data-baseweb="select"] > div, input, textarea { background-color: #ffffff !important; color: #111827 !important; border: 1.5px solid #65a30d !important; }
ul[role="listbox"], ul[role="listbox"] li { background-color: #ffffff !important; color: #111827 !important; }
.stButton button[kind="primary"], .stFormSubmitButton button { background-color: #365314 !important; border: none !important; border-radius: 10px !important; }
.stButton button[kind="primary"] *, .stFormSubmitButton button * { color: #ffffff !important; font-weight: 600 !important; }
.stButton button[kind="secondary"] { background-color: #ffffff !important; border: 1.5px solid #65a30d !important; border-radius: 10px !important; }
.stButton button[kind="secondary"] * { color: #111827 !important; font-weight: 600 !important; }
.notice-card { background-color: #ffffff; border: 1.5px solid #84cc16; border-left: 7px solid #365314; border-radius: 12px; padding: 18px 22px; margin-bottom: 14px; box-shadow: 0 3px 10px rgba(0,0,0,0.05); }
</style>
""", unsafe_allow_html=True)

@st.dialog("⚠️ Confirm Permanent Deletion")
def confirm_delete_notice(notice_item, all_notices, file_path):
    st.warning(f"Are you sure you want to permanently delete **{notice_item['title']}**? This cannot be undone.")
    c1, c2 = st.columns(2)
    if c1.button("🗑️ Yes, Delete Permanently", type="primary", use_container_width=True):
        all_notices.remove(notice_item)
        with open(file_path, "w") as f:
            json.dump(all_notices, f, indent=2)
        st.rerun()
    if c2.button("Cancel", use_container_width=True):
        st.rerun()

st.title("📢 Notice Board & Announcements")

notices_file = "assets/notices.json"
os.makedirs("assets", exist_ok=True)
notices = json.load(open(notices_file)) if os.path.exists(notices_file) else []

# ADMIN-ONLY NOTICE PUBLISHER
if st.session_state.is_admin:
    with st.expander("✍️ [Admin] Post a New Notice", expanded=True):
        with st.form("new_notice_form", clear_on_submit=True):
            n_cat = st.selectbox("Category", ["New Batch", "Exam & Test Schedule", "Scholarship Test", "Holiday / Circular"])
            n_title = st.text_input("Notice Headline")
            n_body = st.text_area("Notice Details")
            if st.form_submit_button("📢 Publish Notice", type="primary"):
                if n_title.strip() and n_body.strip():
                    notices.insert(0, {
                        "category": n_cat,
                        "title": n_title.strip(),
                        "body": n_body.strip(),
                        "date": datetime.now().strftime("%d %b %Y, %I:%M %p")
                    })
                    with open(notices_file, "w") as f:
                        json.dump(notices, f, indent=2)
                    st.success("✅ Notice published!")
                    st.rerun()
                else:
                    st.warning("Please enter both a headline and details.")

st.divider()

# PUBLIC NOTICE LIST (VISIBLE TO ALL VISITORS)
filter_cat = st.selectbox("Filter by Category:", ["All Notices", "New Batch", "Exam & Test Schedule", "Scholarship Test", "Holiday / Circular"])
filtered = notices if filter_cat == "All Notices" else [n for n in notices if n["category"] == filter_cat]

if filtered:
    for idx, n in enumerate(filtered):
        st.markdown(f"""
        <div class="notice-card">
            <span style="font-size:0.85rem; font-weight:700; color:#365314 !important;">📌 {n['category']} • Posted on {n['date']}</span>
            <h3 style="margin:6px 0;">{n['title']}</h3>
            <p style="margin:0; font-size:1.02rem; line-height:1.5;">{n['body']}</p>
        </div>
        """, unsafe_allow_html=True)
        if st.session_state.is_admin:
            if st.button("🗑️ Delete Notice", key=f"del_not_{idx}"):
                confirm_delete_notice(n, notices, notices_file)
else:
    st.info("No notices available in this category yet.")

st.divider()
if st.button("🏠 Back to Main Page", use_container_width=True):
    st.switch_page("main.py")

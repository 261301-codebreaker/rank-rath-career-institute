import streamlit as st
import streamlit.components.v1 as components
import base64, os, json
from datetime import datetime

st.set_page_config(page_title="RANK RATH Career Institute | Home", page_icon="🎓", layout="wide")

# Point directly to rank_rath/assets/ regardless of where Streamlit runs from
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)

# Initialize Admin Session State
if "is_admin" not in st.session_state:
    st.session_state.is_admin = False

st.markdown("""
<style>
#MainMenu, footer {visibility: hidden;}
.block-container { padding-top: 1rem !important; max-width: 100% !important; }
.stApp { background-color: #f9fced !important; color: #111827 !important; }
[data-testid="stSidebar"] { background-color: #eef7c8 !important; border-right: 2px solid #a3e635; }
h1, h2, h3, h4, p, span, label, div, [data-testid="stSidebarNav"] span, .stTabs [data-baseweb="tab"] p { color: #111827 !important; }
.stButton button[kind="primary"], .stLinkButton a { background-color: #365314 !important; border: 2px solid #365314 !important; border-radius: 10px !important; }
.stButton button[kind="primary"] *, .stLinkButton a * { color: #ffffff !important; font-weight: 600 !important; }
.stButton button[kind="secondary"] { background-color: #ffffff !important; border: 2px solid #65a30d !important; border-radius: 10px !important; }
.stButton button[kind="secondary"] * { color: #111827 !important; font-weight: 600 !important; }
.box, .course-card { background-color: #ffffff !important; border: 2px solid #65a30d !important; border-radius: 14px; padding: 22px; margin: 10px 0; box-shadow: 0 4px 12px rgba(0,0,0,0.06); }
.notice-item { background-color: #ffffff; border-left: 6px solid #365314; border-top: 1px solid #d9f99d; border-right: 1px solid #d9f99d; border-bottom: 1px solid #d9f99d; border-radius: 10px; padding: 14px 18px; margin-bottom: 10px; }
</style>
""", unsafe_allow_html=True)

# 1. FULL-WIDTH LOGO (Supports both logo.png and logo.jpg)
logo_path = os.path.join(ASSETS_DIR, "logo.png")
if not os.path.exists(logo_path):
    logo_path = os.path.join(ASSETS_DIR, "logo.jpg")

if os.path.exists(logo_path):
    ext = logo_path.split(".")[-1]
    b64_logo = base64.b64encode(open(logo_path, "rb").read()).decode()
    st.markdown(f'<div style="width:100%; background:#1e1e1e; border-radius:14px; overflow:hidden; margin-bottom:18px;"><img src="data:image/{ext};base64,{b64_logo}" style="width:100%; max-height:400px; object-fit:contain; display:block; margin:auto;" /></div>', unsafe_allow_html=True)

# Admin Status Badge if logged in
if st.session_state.is_admin:
    st.success("🔓 **Admin Mode Active:** PDF Uploaders, Banner Manager & Notice Board Editor are unlocked across all pages.")

# 2. TOP ACTION BUTTONS (WITH STUDENT LOGIN RIGHT AT THE TOP)
inst_phone = st.secrets.get("INSTITUTE_PHONE", "+910000000000")
inst_wa = st.secrets.get("INSTITUTE_WHATSAPP", "910000000000")

c1, c2, c3, c4 = st.columns(4)
with c1:
    stu_label = f"🎓 {st.session_state['student_name']}" if st.session_state.get("student_phone") else "🔐 Student Login / Register"
    if st.button(stu_label, use_container_width=True, type="primary"):
        st.switch_page("pages/12_Student_Login.py")
with c2:
    if st.button("📝 Admission Enquiry", use_container_width=True, type="primary"):
        st.switch_page("pages/8_Admission_Enquiry.py")
with c3:
    st.link_button("💬 WhatsApp Us", f"https://wa.me{inst_wa}", use_container_width=True)
with c4:
    st.link_button("📞 Call Now", f"tel:{inst_phone}", use_container_width=True)

st.divider()

# 3. AUTO-SLIDING BANNER (UPLOADER SHOWN ONLY TO ADMIN)
if st.session_state.is_admin:
    with st.expander("🖼️ [Admin] Upload / Manage Sliding Banner Photos"):
        uploaded_slides = st.file_uploader("Upload up to 3 banner images", type=["png", "jpg", "jpeg"], accept_multiple_files=True)
        if uploaded_slides:
            for i, f in enumerate(uploaded_slides[:3], start=1):
                with open(os.path.join(ASSETS_DIR, f"slide_{i}.png"), "wb") as out:
                    out.write(f.getbuffer())
            st.success("✅ Banner photos updated!")

slides_html = []
for i in range(1, 4):
    p = os.path.join(ASSETS_DIR, f"slide_{i}.png")
    if os.path.exists(p):
        b64 = base64.b64encode(open(p, "rb").read()).decode()
        slides_html.append(f'<div class="slide"><img src="data:image/png;base64,{b64}"/></div>')
    else:
        slides_html.append('<div class="slide"><h2>🎓 RANK RATH Career Institute</h2><p>IIT-JEE • NEET-UG • Foundation (Classes 8th–10th)</p></div>')

components.html(f"""
<style>
  .wrap {{position:relative;height:260px;overflow:hidden;border-radius:14px;border:2px solid #65a30d;background:#fff;}}
  .track {{display:flex;width:300%;height:100%;transition:transform .7s ease;}}
  .slide {{width:33.3333%;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#111827;font-family:sans-serif;text-align:center;padding:20px;box-sizing:border-box;}}
  .slide img {{width:100%;height:100%;object-fit:cover;}}
</style>
<div class="wrap"><div class="track" id="t">{''.join(slides_html)}</div></div>
<script>
  let i = 0, t = document.getElementById('t');
  setInterval(() => {{ i = (i + 1) % 3; t.style.transform = 'translateX(-' + (i * 33.3333) + '%)'; }}, 3500);
</script>
""", height=275)

st.divider()

# 4. "WHAT IS YOUR GOAL?" -> AUTOMATIC COURSE SELECTOR
st.subheader("🎯 What is Your Goal?")
if "goal" not in st.session_state:
    st.session_state.goal = "JEE"

g1, g2, g3 = st.columns(3)
for col, key, label in [(g1, "JEE", "🚀 JEE"), (g2, "NEET", "🩺 NEET"), (g3, "FOUNDATION", "🌱 Foundation")]:
    with col:
        if st.button(label, use_container_width=True, type="primary" if st.session_state.goal == key else "secondary"):
            st.session_state.goal = key
            st.rerun()

goal_map = {
    "JEE": ("🚀 JEE Main & Advanced", "Class 11th, 12th & Dropper | Physics, Chemistry & Mathematics", "pages/2_JEE_Courses.py"),
    "NEET": ("🩺 NEET-UG Medical", "Class 11th, 12th & Dropper | Physics, Chemistry & Biology", "pages/3_NEET_Courses.py"),
    "FOUNDATION": ("🌱 Foundation & Olympiad", "Class 8th–10th | Science, Maths, English, SST & MAT", "pages/4_Foundation_Courses.py"),
}
title, desc, target_page = goal_map[st.session_state.goal]
st.markdown(f'<div class="course-card" style="text-align:center;"><h3>{title}</h3><p>{desc}</p></div>', unsafe_allow_html=True)
if st.button("Open Full Course & Chapter Notes →", use_container_width=True, type="primary"):
    st.switch_page(target_page)

st.divider()

# 5. LIVE NOTICE BOARD RIGHT ON MAIN PAGE
st.subheader("📢 Latest Notice Board")
notices_file = os.path.join(ASSETS_DIR, "notices.json")
notices = json.load(open(notices_file)) if os.path.exists(notices_file) else []

if notices:
    for n in notices[:3]:
        st.markdown(f"""
        <div class="notice-item">
            <span style="font-size:0.82rem; font-weight:700; color:#365314 !important;">[{n['category']}] • {n['date']}</span>
            <h4 style="margin:4px 0;">{n['title']}</h4>
            <p style="margin:0;">{n['body']}</p>
        </div>
        """, unsafe_allow_html=True)
else:
    st.info("No new notices posted yet.")

if st.button("View All Notices & Updates →", use_container_width=True):
    st.switch_page("pages/10_Notice_Board.py")

st.divider()

# 6. FOOTER + DISCREET ADMIN LOGIN PANEL
f1, f2 = st.columns([3, 1])
with f1:
    st.caption("© 2026 RANK RATH Career Institute. All Rights Reserved.")
with f2:
    with st.expander("🔐 Admin Access"):
        if not st.session_state.is_admin:
            uid = st.text_input("Admin ID", key="adm_id")
            pwd = st.text_input("Password", type="password", key="adm_pwd")
            if st.button("Sign In", use_container_width=True, type="primary"):
                valid_id = st.secrets.get("ADMIN_ID", "rankrath_admin")
                valid_pwd = st.secrets.get("ADMIN_PASS", "RankRath@2026")
                if uid == valid_id and pwd == valid_pwd:
                    st.session_state.is_admin = True
                    st.rerun()
                else:
                    st.error("Invalid Admin ID or Password")
        else:
            st.write("Signed in as **Admin**")
            if st.button("🚪 Sign Out", use_container_width=True):
                st.session_state.is_admin = False
                st.rerun()

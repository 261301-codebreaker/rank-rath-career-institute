import streamlit as st

st.set_page_config(page_title="RANK RATH Career Institute | About Us", page_icon="🎓", layout="wide")

st.markdown("""
<style>
#MainMenu, footer, header {visibility: hidden;}
.stApp { background-color: #f9fced !important; color: #111827 !important; }
[data-testid="stSidebar"] { background-color: #eef7c8 !important; border-right: 2px solid #a3e635; }

/* Lock all text colors for maximum readability */
h1, h2, h3, h4, p, li, span, label, div,
[data-testid="stSidebarNav"] span {
    color: #111827 !important;
}

.hero-card {
    background-color: #ffffff;
    border: 2px solid #65a30d;
    border-left: 8px solid #365314;
    border-radius: 14px;
    padding: 28px 32px;
    margin-bottom: 22px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.06);
}

.offer-card {
    background-color: #ffffff;
    border: 1.5px solid #84cc16;
    border-radius: 12px;
    padding: 18px 20px;
    margin-bottom: 14px;
    height: 100%;
    box-shadow: 0 2px 6px rgba(0,0,0,0.04);
}

.mv-card {
    background-color: #ffffff;
    border: 2px solid #65a30d;
    border-top: 6px solid #365314;
    border-radius: 14px;
    padding: 24px;
    height: 100%;
    box-shadow: 0 4px 10px rgba(0,0,0,0.05);
}

.stButton button[kind="primary"] {
    background-color: #365314 !important;
    border: none !important;
    border-radius: 10px !important;
}
.stButton button[kind="primary"] * {
    color: #ffffff !important;
    font-weight: 600 !important;
}
</style>
""", unsafe_allow_html=True)

# 1. HEADER & OVERVIEW
st.title("ℹ️ About Rank Rath Career Institute")

st.markdown("""
<div class="hero-card">
    <h3 style="margin-top:0;">Welcome to RANK RATH CAREER INSTITUTE</h3>
    <p style="font-size: 1.1rem; line-height: 1.6; margin-bottom:0;">
        <b>RANK RATH CAREER INSTITUTE</b> is a dedicated educational platform committed to providing quality education, academic guidance, and comprehensive learning resources to students.
    </p>
</div>
""", unsafe_allow_html=True)

# 2. WHAT WE OFFER (CLEAN 2-COLUMN GRID)
st.subheader("✨ What We Offer")

offerings = [
    ("🚀 JEE Preparation", "Learning resources and academic support for JEE Main and JEE Advanced aspirants."),
    ("🩺 NEET Preparation", "Quality study materials and preparation resources for medical aspirants."),
    ("📝 Subject-Wise Notes", "Easy access to downloadable Physics, Chemistry, Mathematics, and Biology notes."),
    ("📚 Study Materials", "Well-organized study materials for effective learning and revision."),
    ("✍️ Practice Questions", "Important questions, MCQs, and practice papers for better preparation."),
    ("📊 Test Series", "Information about tests, assessments, and examination practice."),
    ("📖 Previous Year Questions", "Useful previous year questions to understand examination patterns."),
    ("📢 Academic Updates", "Latest educational notices, exam updates, and important announcements."),
    ("🌱 Foundation Courses", "Learning resources for school-level and foundation students."),
    ("💻 Digital Learning Resources", "A convenient platform to access and download educational content anytime.")
]

col1, col2 = st.columns(2)
for idx, (title, desc) in enumerate(offerings):
    target_col = col1 if idx % 2 == 0 else col2
    with target_col:
        st.markdown(f"""
        <div class="offer-card">
            <h4 style="margin:0 0 6px 0;">{title}</h4>
            <p style="margin:0; font-size:0.98rem;">{desc}</p>
        </div>
        """, unsafe_allow_html=True)

st.divider()

# 3. MISSION, VISION & COMMITMENT (3-COLUMN CARDS)
m_col, v_col, c_col = st.columns(3)

with m_col:
    st.markdown("""
    <div class="mv-card">
        <h3>🎯 Our Mission</h3>
        <p style="font-size:1.02rem; line-height:1.5;">
            To make quality education, learning resources, and academic guidance accessible to every student.
        </p>
    </div>
    """, unsafe_allow_html=True)

with v_col:
    st.markdown("""
    <div class="mv-card">
        <h3>🔭 Our Vision</h3>
        <p style="font-size:1.02rem; line-height:1.5;">
            To empower students with the right knowledge, guidance, and resources to achieve their academic goals.
        </p>
    </div>
    """, unsafe_allow_html=True)

with c_col:
    st.markdown("""
    <div class="mv-card">
        <h3>🤝 Our Commitment</h3>
        <p style="font-size:1.02rem; line-height:1.5;">
            We are committed to providing useful educational content, organized study materials, and a student-friendly learning experience.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# 4. BOTTOM CALL TO ACTION
cta1, cta2 = st.columns(2)
with cta1:
    if st.button("📝 Enquire for Admission →", use_container_width=True, type="primary"):
        st.switch_page("pages/8_Admission_Enquiry.py")
with cta2:
    if st.button("🏠 Back to Main Page", use_container_width=True):
        st.switch_page("main.py")


st.caption("© 2026 RANK RATH Career Institute. All Rights Reserved.")

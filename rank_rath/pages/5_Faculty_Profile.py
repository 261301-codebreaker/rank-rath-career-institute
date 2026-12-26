import streamlit as st
import base64, os

st.set_page_config(page_title="RANK RATH Career Institute | Faculty", page_icon="🎓", layout="wide")

st.markdown("""
<style>
#MainMenu, footer, header {visibility: hidden;}
.stApp { background-color: #f9fced !important; color: #111827 !important; }
[data-testid="stSidebar"] { background-color: #eef7c8 !important; border-right: 2px solid #a3e635; }

h1, h2, h3, h4, p, li, span, label, div,
[data-testid="stSidebarNav"] span {
    color: #111827 !important;
}

.intro-card {
    background-color: #ffffff;
    border: 2px solid #65a30d;
    border-left: 8px solid #365314;
    border-radius: 14px;
    padding: 24px 28px;
    margin-bottom: 24px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.05);
}

.faculty-card {
    background-color: #ffffff;
    border: 2px solid #65a30d;
    border-radius: 16px;
    padding: 24px;
    margin-bottom: 24px;
    box-shadow: 0 4px 14px rgba(0,0,0,0.06);
}

.motto-banner {
    background-color: #eef7c8;
    border-left: 5px solid #365314;
    padding: 10px 16px;
    border-radius: 8px;
    font-weight: 600;
    margin-top: 12px;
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

# Point directly to rank_rath/assets/ regardless of where Streamlit runs from
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def get_photo_html(base_name, teacher_name):
    for ext in ["png", "jpg", "jpeg"]:
        path = os.path.join(BASE_DIR, "assets", f"{base_name}.{ext}")
        if os.path.exists(path):
            b64 = base64.b64encode(open(path, "rb").read()).decode()
            return f'<img src="data:image/{ext};base64,{b64}" style="width:100%; max-width:240px; height:270px; object-fit:cover; border-radius:14px; border:3px solid #65a30d; display:block; margin:auto;" />'
    return f'<div style="width:100%; max-width:240px; height:270px; border:2px dashed #65a30d; border-radius:14px; display:flex; align-items:center; justify-content:center; text-align:center; padding:15px; margin:auto; background:#f8fafc;">📸 Save photo as<br><b>assets/{base_name}.png</b></div>'

# 1. HEADER & INTRO
st.title("👨‍🏫 Our Faculty")

st.markdown("""
<div class="intro-card">
    <p style="font-size:1.08rem; line-height:1.6; margin:0;">
        At <b>RANK RATH CAREER INSTITUTE</b>, we believe that experienced guidance, strong conceptual understanding, and dedicated teaching play an important role in a student's success. Our faculty members are committed to helping students build strong fundamentals and achieve excellence in competitive examinations.
    </p>
</div>
""", unsafe_allow_html=True)

# 2. FACULTY PROFILES DATA (IN EXACT ORDER)
faculty_list = [
    {
        "img": "prakash",
        "name": "1. Prakash Sir",
        "role": "Physics Faculty | JEE Main | JEE Advanced | NEET",
        "details": [
            ("Qualification", "B.Tech, M.Tech from BIT Mesra"),
            ("Experience", "8+ Years"),
            ("Subject Expertise", "Physics"),
            ("Teaching Specialization", "Conceptual Physics, Numerical Problem Solving, Mechanics, Electrodynamics, and Modern Physics"),
            ("Teaching Approach", "Concept-Based Learning, Analytical Thinking, and Advanced Problem-Solving Techniques")
        ],
        "about": "Prakash Sir is a dedicated Physics educator focused on developing strong conceptual understanding and analytical abilities among students. His teaching approach emphasizes simplifying complex physical concepts, connecting theory with practical applications, and developing effective problem-solving skills for competitive examinations like JEE and NEET.",
        "motto": "Concept Clarity • Logical Thinking • Problem Solving"
    },
    {
        "img": "vijay",
        "name": "2. Vijay Sir",
        "role": "Chemistry Faculty | JEE Main | JEE Advanced | NEET",
        "details": [
            ("Experience", "15+ Years"),
            ("Subject Expertise", "Chemistry"),
            ("Teaching Specialization", "Physical Chemistry, Organic Chemistry, and Inorganic Chemistry"),
            ("Teaching Approach", "Strong Fundamentals, Conceptual Understanding, and Smart Problem-Solving Strategies")
        ],
        "about": "Vijay Sir focuses on helping students develop a clear understanding of Chemistry through systematic teaching and structured learning. His teaching approach emphasizes strengthening fundamental concepts, understanding chemical reactions, mastering important principles, and improving accuracy in competitive examination preparation.",
        "motto": "Strong Concepts • Smart Strategies • Better Results"
    },
    {
        "img": "devendra",
        "name": "3. Devendra Sir",
        "role": "Biology Faculty | NEET | Foundation",
        "details": [
            ("Experience", "20+ Years"),
            ("Subject Expertise", "Biology"),
            ("Teaching Specialization", "Botany, Zoology, Human Physiology, and Biological Concepts"),
            ("Teaching Approach", "Conceptual Learning, Systematic Explanation, and Exam-Oriented Preparation")
        ],
        "about": "Devendra Sir focuses on making Biology easy to understand through systematic explanations and concept-based learning. His teaching approach emphasizes developing a strong understanding of biological processes, important terminology, diagrams, and scientific concepts to help students prepare effectively for NEET and other academic examinations.",
        "motto": "Easy Learning • Clear Concepts • Better Results"
    },
    {
        "img": "sunil",
        "name": "4. Sunil Sir",
        "role": "Mathematics Faculty | JEE Main | JEE Advanced | Foundation",
        "details": [
            ("Qualification", "B.Tech, M.Tech from IIT Patna"),
            ("Experience", "6+ Years"),
            ("Subject Expertise", "Mathematics"),
            ("Teaching Specialization", "Algebra, Calculus, Coordinate Geometry, and Trigonometry"),
            ("Teaching Approach", "Logical Reasoning, Mathematical Accuracy, and Systematic Problem Solving")
        ],
        "about": "Sunil Sir focuses on developing mathematical thinking and problem-solving abilities among students. His teaching approach emphasizes building strong fundamentals, understanding mathematical concepts, improving calculation skills, and applying effective techniques to solve challenging problems in competitive examinations.",
        "motto": "Practice • Precision • Perfection"
    }
]

# 3. RENDER EACH FACULTY CARD
for fac in faculty_list:
    st.markdown('<div class="faculty-card">', unsafe_allow_html=True)
    col_img, col_info = st.columns([1, 2.6])
    
    with col_img:
        st.markdown(get_photo_html(fac["img"], fac["name"]), unsafe_allow_html=True)
        
    with col_info:
        st.markdown(f"<h3 style='margin:0;'>{fac['name']}</h3>", unsafe_allow_html=True)
        st.markdown(f"<p style='font-weight:700; color:#365314 !important; margin:4px 0 12px 0;'>{fac['role']}</p>", unsafe_allow_html=True)
        
        for label, val in fac["details"]:
            st.markdown(f"<p style='margin:3px 0;'><b>• {label}:</b> {val}</p>", unsafe_allow_html=True)
            
        st.markdown(f"<p style='margin-top:12px; line-height:1.55;'><b>About Faculty:</b> {fac['about']}</p>", unsafe_allow_html=True)
        st.markdown(f"<div class='motto-banner'>🎯 Teaching Motto: {fac['motto']}</div>", unsafe_allow_html=True)
        
    st.markdown('</div>', unsafe_allow_html=True)

# 4. BOTTOM NAVIGATION
c1, c2 = st.columns(2)
with c1:
    if st.button("📝 Book a Free Demo Class →", use_container_width=True, type="primary"):
        st.switch_page("pages/8_Admission_Enquiry.py")
with c2:
    if st.button("🏠 Back to Main Page", use_container_width=True):
        st.switch_page("main.py")

st.caption("© 2026 RANK RATH Career Institute. All Rights Reserved.")

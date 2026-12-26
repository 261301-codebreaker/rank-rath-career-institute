import streamlit as st
import os, re

st.set_page_config(page_title="RANK RATH | JEE Courses", page_icon="🎓", layout="wide")

if "is_admin" not in st.session_state:
    st.session_state.is_admin = False

st.markdown("""
<style>
#MainMenu, footer, header {visibility: hidden;}
.stApp {background-color: #f9fced !important; color: #111827 !important;}
[data-testid='stSidebar'] {background-color: #eef7c8 !important; border-right: 2px solid #a3e635;}
h1, h2, h3, h4, p, span, label, div, [data-testid="stSidebarNav"] span, .stTabs [data-baseweb="tab"] p {color: #111827 !important;}

div[data-baseweb="select"] > div {background-color: #ffffff !important; border: 1.5px solid #65a30d !important;}
ul[role="listbox"], ul[role="listbox"] li {background-color: #ffffff !important; color: #111827 !important;}
[data-testid="stFileUploader"] section {background-color: #ffffff !important; border: 1.5px dashed #65a30d !important;}
[data-testid="stFileUploader"] button, .stDownloadButton button {background-color: #365314 !important; color: #ffffff !important; border: none !important;}
[data-testid="stFileUploader"] button *, .stDownloadButton button * {color: #ffffff !important; font-weight: 600 !important;}

.box {border: 2px solid #65a30d; border-radius: 12px; padding: 30px; text-align: center; background: #ffffff;}
</style>
""", unsafe_allow_html=True)

st.title("🚀 JEE Courses (Main & Advanced)")

jee_data = {
    "⚛️ Physics": [
        "11th - 1. Units and Measurements",
        "11th - 2. Motion in a Straight Line",
        "11th - 3. Motion in a Plane",
        "11th - 4. Laws of Motion",
        "11th - 5. Work, Energy and Power",
        "11th - 6. System of Particles and Rotational Motion",
        "11th - 7. Gravitation",
        "11th - 8. Mechanical Properties of Solids",
        "11th - 9. Mechanical Properties of Fluids",
        "11th - 10. Thermal Properties of Matter",
        "11th - 11. Thermodynamics",
        "11th - 12. Kinetic Theory",
        "11th - 13. Oscillations",
        "11th - 14. Waves",
        "12th - 1. Electric Charges and Fields",
        "12th - 2. Electrostatic Potential and Capacitance",
        "12th - 3. Current Electricity",
        "12th - 4. Moving Charges and Magnetism",
        "12th - 5. Magnetism and Matter",
        "12th - 6. Electromagnetic Induction",
        "12th - 7. Alternating Current",
        "12th - 8. Electromagnetic Waves",
        "12th - 9. Ray Optics and Optical Instruments",
        "12th - 10. Wave Optics",
        "12th - 11. Dual Nature of Radiation and Matter",
        "12th - 12. Atoms",
        "12th - 13. Nuclei",
        "12th - 14. Semiconductor Electronics"
    ],
    "🧪 Chemistry": [
        "11th - 1. Some Basic Concepts of Chemistry",
        "11th - 2. Structure of Atom",
        "11th - 3. Classification of Elements and Periodicity",
        "11th - 4. Chemical Bonding and Molecular Structure",
        "11th - 5. Thermodynamics",
        "11th - 6. Equilibrium",
        "11th - 7. Redox Reactions",
        "11th - 8. Organic Chemistry - Basic Principles & Techniques",
        "11th - 9. Hydrocarbons",
        "12th - 1. Solutions",
        "12th - 2. Electrochemistry",
        "12th - 3. Chemical Kinetics",
        "12th - 4. The d- and f-Block Elements",
        "12th - 5. Coordination Compounds",
        "12th - 6. Haloalkanes and Haloarenes",
        "12th - 7. Alcohols, Phenols and Ethers",
        "12th - 8. Aldehydes, Ketones and Carboxylic Acids",
        "12th - 9. Amines",
        "12th - 10. Biomolecules"
    ],
    "📐 Mathematics": [
        "11th - 1. Sets",
        "11th - 2. Relations and Functions",
        "11th - 3. Trigonometric Functions",
        "11th - 4. Complex Numbers and Quadratic Equations",
        "11th - 5. Linear Inequalities",
        "11th - 6. Permutations and Combinations",
        "11th - 7. Binomial Theorem",
        "11th - 8. Sequences and Series",
        "11th - 9. Straight Lines",
        "11th - 10. Conic Sections",
        "11th - 11. Introduction to Three Dimensional Geometry",
        "11th - 12. Limits and Derivatives",
        "11th - 13. Statistics",
        "11th - 14. Probability",
        "12th - 1. Relations and Functions",
        "12th - 2. Inverse Trigonometric Functions",
        "12th - 3. Matrices",
        "12th - 4. Determinants",
        "12th - 5. Continuity and Differentiability",
        "12th - 6. Application of Derivatives",
        "12th - 7. Integrals",
        "12th - 8. Application of Integrals",
        "12th - 9. Differential Equations",
        "12th - 10. Vector Algebra",
        "12th - 11. Three Dimensional Geometry",
        "12th - 12. Linear Programming",
        "12th - 13. Probability"
    ]
}

t1, t2, t3, t4 = st.tabs(["📝 Chapter Notes (PDF)", "ℹ️ Course Info", "📖 Full Syllabus", "🏆 JEE Results"])

with t1:
    sub_tabs = st.tabs(list(jee_data.keys()))
    for tab, (sub, chapters) in zip(sub_tabs, jee_data.items()):
        with tab:
            col_left, col_right = st.columns([1.2, 1.8])
            with col_left:
                chap = st.selectbox(f"Select {sub} Chapter:", chapters, key=f"jee_{sub}")
            
            folder = re.sub(r'[^a-zA-Z0-9_/]', '_', f"assets/notes/JEE/{sub}/{chap}")
            os.makedirs(folder, exist_ok=True)
            
            with col_right:
                st.write(f"**📄 Notes for: {chap}**")
                if st.session_state.is_admin:
                    up = st.file_uploader("📤 [Admin] Upload PDF for this chapter", type=["pdf"], key=f"up_{folder}")
                    if up:
                        with open(os.path.join(folder, up.name), "wb") as f:
                            f.write(up.getbuffer())
                        st.success(f"✅ Uploaded {up.name}!")
                
                pdfs = [f for f in os.listdir(folder) if f.endswith(".pdf")]
                if pdfs:
                    for pdf in pdfs:
                        file_path = os.path.join(folder, pdf)
                        if st.session_state.is_admin:
                            c1, c2, c3 = st.columns([2.8, 1.2, 0.8])
                            c1.write(f"📎 {pdf}")
                            with open(file_path, "rb") as f:
                                c2.download_button("⬇️ Download", f, file_name=pdf, mime="application/pdf", key=f"dl_{file_path}")
                            if c3.button("🗑️", key=f"del_{file_path}", help="Delete PDF"):
                                os.remove(file_path)
                                st.rerun()
                        else:
                            c1, c2 = st.columns([3, 1.2])
                            c1.write(f"📎 {pdf}")
                            with open(file_path, "rb") as f:
                                c2.download_button("⬇️ Download", f, file_name=pdf, mime="application/pdf", key=f"dl_{file_path}")
                else:
                    st.info("No PDF notes uploaded for this chapter yet.")

with t2:
    st.markdown('<div class="box"><h3>Batch Details, Timings & Eligibility</h3><p>Empty space for JEE course info</p></div>', unsafe_allow_html=True)
with t3:
    st.markdown('<div class="box"><h3>Complete JEE Main & Advanced Syllabus</h3><p>Empty space for syllabus</p></div>', unsafe_allow_html=True)
with t4:
    st.markdown('<div class="box"><h3>JEE Toppers & Selections</h3><p>Empty space for results</p></div>', unsafe_allow_html=True)

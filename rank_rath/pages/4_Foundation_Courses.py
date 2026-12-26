import streamlit as st
import os, re, razorpay
from supabase import create_client

st.set_page_config(page_title="RANK RATH | Foundation Courses", page_icon="🎓", layout="wide")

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
.stButton button[kind="primary"], .stDownloadButton button, .stLinkButton a {background-color: #365314 !important; color: #ffffff !important; border: none !important;}
.stButton button[kind="primary"] *, .stDownloadButton button *, .stLinkButton a * {color: #ffffff !important; font-weight: 600 !important;}
.box {border: 2px solid #65a30d; border-radius: 12px; padding: 30px; text-align: center; background: #ffffff;}
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def get_clients():
    db = create_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_KEY"])
    rzp = razorpay.Client(auth=(st.secrets["RAZORPAY_KEY_ID"], st.secrets["RAZORPAY_KEY_SECRET"]))
    return db, rzp

db, rzp = get_clients()
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

qp = st.query_params
if qp.get("razorpay_payment_link_status") == "paid" and qp.get("unlocked_pdf") and qp.get("stu_phone"):
    db.table("purchases").upsert({
        "phone": qp["stu_phone"],
        "pdf_id": qp["unlocked_pdf"],
        "payment_id": qp.get("razorpay_payment_id", "paid")
    }).execute()
    st.session_state.student_phone = qp["stu_phone"]
    st.query_params.clear()
    st.success("🎉 ₹5 Payment verified! Your PDF is permanently unlocked.")

st.title("🌱 Foundation Courses (Classes 8th, 9th & 10th)")

foundation_data = {
    "Class 8th": {
        "🔬 Science": ["Crop Production", "Microorganisms", "Force & Pressure", "Friction", "Sound", "Light", "Chemical Effects of Current"],
        "📐 Mathematics": ["Rational Numbers", "Linear Equations", "Quadrilaterals", "Squares & Square Roots", "Mensuration", "Exponents & Powers"],
        "📖 English": ["Grammar & Composition", "Literature Prose", "Poetry", "Reading Comprehension"],
        "🌍 Social Science": ["History", "Geography", "Civics"],
        "🧠 Mental Ability (MAT)": ["Number Series", "Coding-Decoding", "Blood Relations", "Direction Sense"]
    },
    "Class 9th": {
        "🔬 Science": ["Matter in Our Surroundings", "Atoms & Molecules", "The Fundamental Unit of Life", "Tissues", "Motion", "Force & Laws of Motion", "Gravitation", "Work & Energy"],
        "📐 Mathematics": ["Number Systems", "Polynomials", "Coordinate Geometry", "Linear Equations in Two Variables", "Lines & Angles", "Triangles", "Circles", "Surface Areas & Volumes"],
        "📖 English": ["Grammar & Writing", "Beehive Prose & Poetry", "Moments Supplementary"],
        "🌍 Social Science": ["India & Contemporary World-I", "Contemporary India-I", "Democratic Politics-I", "Economics"],
        "🧠 Mental Ability (MAT)": ["Verbal Reasoning", "Non-Verbal Reasoning", "Puzzles & Seating"]
    },
    "Class 10th": {
        "🔬 Science": ["Chemical Reactions & Equations", "Acids, Bases & Salts", "Metals & Non-metals", "Carbon & its Compounds", "Life Processes", "Control & Coordination", "Light: Reflection & Refraction", "Electricity", "Magnetic Effects of Current"],
        "📐 Mathematics": ["Real Numbers", "Polynomials", "Pair of Linear Equations", "Quadratic Equations", "Arithmetic Progressions", "Triangles", "Trigonometry", "Circles", "Statistics & Probability"],
        "📖 English": ["Grammar & Analytical Paragraph", "First Flight", "Footprints Without Feet"],
        "🌍 Social Science": ["History", "Geography", "Political Science", "Economics"],
        "🧠 Mental Ability (MAT)": ["NTSE Stage-1 Practice", "Logical Venn Diagrams", "Analogy & Classification"]
    }
}

t1, t2, t3, t4 = st.tabs(["📝 Chapter Notes (PDF)", "ℹ️ Course Info", "📖 Full Syllabus", "🏆 Board & Olympiad Results"])

with t1:
    cls = st.selectbox("Select Class:", list(foundation_data.keys()))
    sub_tabs = st.tabs(list(foundation_data[cls].keys()))
    for tab, (sub, chapters) in zip(sub_tabs, foundation_data[cls].items()):
        with tab:
            col_left, col_right = st.columns([1.2, 1.8])
            with col_left:
                chap = st.selectbox(f"Select {sub} Chapter:", chapters, key=f"fnd_{cls}_{sub}")
            
            rel_folder = re.sub(r'[^a-zA-Z0-9_/]', '_', f"assets/notes/Foundation/{cls}/{sub}/{chap}")
            folder = os.path.join(BASE_DIR, rel_folder)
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
                    phone = st.session_state.get("student_phone")
                    for pdf in pdfs:
                        file_path = os.path.join(folder, pdf)
                        pdf_id = f"Foundation/{cls}/{chap}/{pdf}"
                        if st.session_state.is_admin:
                            c1, c2, c3 = st.columns([2.8, 1.2, 0.8])
                            c1.write(f"📎 {pdf}")
                            with open(file_path, "rb") as f:
                                c2.download_button("⬇️ Download", f, file_name=pdf, mime="application/pdf", key=f"dl_{file_path}")
                            if c3.button("🗑️", key=f"del_{file_path}"):
                                os.remove(file_path)
                                st.rerun()
                        elif not phone:
                            c1, c2 = st.columns([2.6, 1.4])
                            c1.write(f"🔒 {pdf}")
                            if c2.button("🔐 Sign In to Buy (₹5)", key=f"log_{file_path}", use_container_width=True):
                                st.switch_page("pages/12_Student_Login.py")
                        else:
                            owned = db.table("purchases").select("id").eq("phone", phone).eq("pdf_id", pdf_id).execute().data
                            if owned:
                                c1, c2 = st.columns([2.8, 1.2])
                                c1.write(f"🔓 {pdf}")
                                with open(file_path, "rb") as f:
                                    c2.download_button("⬇️ Download", f, file_name=pdf, mime="application/pdf", key=f"dl_{file_path}")
                            else:
                                c1, c2 = st.columns([2.6, 1.4])
                                c1.write(f"🔒 {pdf}")
                                if c2.button("💳 Pay ₹5 to Unlock", key=f"pay_{file_path}", type="primary", use_container_width=True):
                                    link = rzp.payment_link.create({
                                        "amount": 500,
                                        "currency": "INR",
                                        "description": f"RANK RATH Note: {pdf}",
                                        "customer": {"contact": f"+91{phone[-10:]}"},
                                        "callback_url": f"{st.secrets['APP_URL']}/Foundation_Courses?unlocked_pdf={pdf_id}&stu_phone={phone}",
                                        "callback_method": "get"
                                    })
                                    st.link_button("👉 Pay ₹5 Now on Razorpay", link["short_url"], use_container_width=True)
                else:
                    st.info("No PDF notes uploaded for this chapter yet.")

with t2:
    st.markdown('<div class="box"><h3>Class 8th–10th Batch Timings & Details</h3><p>Empty space for Foundation course info</p></div>', unsafe_allow_html=True)
with t3:
    st.markdown('<div class="box"><h3>Boards + Olympiad / NTSE Syllabus</h3><p>Empty space for syllabus</p></div>', unsafe_allow_html=True)
with t4:
    st.markdown('<div class="box"><h3>Class 10th Board & Olympiad Toppers</h3><p>Empty space for results</p></div>', unsafe_allow_html=True)

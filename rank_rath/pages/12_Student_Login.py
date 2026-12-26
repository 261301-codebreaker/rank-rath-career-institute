import streamlit as st
import hashlib
from supabase import create_client

st.set_page_config(page_title="RANK RATH | Student Account", page_icon="🔐", layout="wide")

st.markdown("""
<style>
#MainMenu, footer, header {visibility: hidden;}
.stApp { background-color: #f9fced !important; color: #111827 !important; }
[data-testid="stSidebar"] { background-color: #eef7c8 !important; border-right: 2px solid #a3e635; }
h1, h2, h3, h4, p, span, label, div, [data-testid="stSidebarNav"] span { color: #111827 !important; }
input { background-color: #ffffff !important; color: #111827 !important; border: 1.5px solid #65a30d !important; }
.stButton button[kind="primary"], .stFormSubmitButton button { background-color: #365314 !important; border: none !important; border-radius: 10px !important; }
.stButton button[kind="primary"] *, .stFormSubmitButton button * { color: #ffffff !important; font-weight: 600 !important; }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def get_db():
    return create_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_KEY"])

def hash_pw(pw):
    return hashlib.sha256(pw.encode()).hexdigest()

db = get_db()
st.title("🔐 Student Account (Unlock & Access Notes)")

if st.session_state.get("student_phone"):
    st.success(f"✅ Signed in as **{st.session_state.student_name}** ({st.session_state.student_phone})")
    res = db.table("purchases").select("pdf_id, unlocked_at").eq("phone", st.session_state.student_phone).execute()
    st.subheader(f"📚 Your Unlocked PDFs ({len(res.data)})")
    if res.data:
        for item in res.data:
            st.write(f"🔓 **{item['pdf_id']}**")
    else:
        st.info("You haven't unlocked any PDF notes yet. Go to JEE, NEET, or Foundation Courses to unlock notes for ₹5.")
    if st.button("🚪 Sign Out", type="primary"):
        st.session_state.student_phone = None
        st.session_state.student_name = None
        st.rerun()
else:
    t_login, t_reg = st.tabs(["🔑 Student Sign In", "🆕 Create Account"])
    with t_login:
        with st.form("stu_login"):
            phone = st.text_input("Registered 10-Digit Mobile Number")
            pw = st.text_input("Password", type="password")
            if st.form_submit_button("Sign In", type="primary", use_container_width=True):
                res = db.table("students").select("*").eq("phone", phone.strip()).execute()
                if res.data and res.data[0]["password_hash"] == hash_pw(pw):
                    st.session_state.student_phone = res.data[0]["phone"]
                    st.session_state.student_name = res.data[0]["name"]
                    st.rerun()
                else:
                    st.error("❌ Invalid mobile number or password.")

    with t_reg:
        with st.form("stu_reg"):
            name = st.text_input("Student Full Name")
            phone = st.text_input("10-Digit Mobile Number")
            pw = st.text_input("Create Password", type="password")
            if st.form_submit_button("Create Account", type="primary", use_container_width=True):
                if not name.strip() or len(phone.strip()) < 10 or len(pw) < 4:
                    st.warning("Enter your full name, 10-digit mobile number, and a password (4+ characters).")
                else:
                    existing = db.table("students").select("phone").eq("phone", phone.strip()).execute()
                    if existing.data:
                        st.error("⚠️ Mobile number already registered. Please sign in.")
                    else:
                        db.table("students").insert({"phone": phone.strip(), "name": name.strip(), "password_hash": hash_pw(pw)}).execute()
                        st.session_state.student_phone = phone.strip()
                        st.session_state.student_name = name.strip()
                        st.success("✅ Account created!")
                        st.rerun()

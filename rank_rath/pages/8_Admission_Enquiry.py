import streamlit as st
import json, os, smtplib, urllib.parse
from email.mime.text import MIMEText
from datetime import datetime

st.set_page_config(page_title="RANK RATH Career Institute | Admission Enquiry", page_icon="📝", layout="wide")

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
.step-card { background-color: #ffffff; border: 2px solid #65a30d; border-top: 6px solid #365314; border-radius: 12px; padding: 18px; text-align: center; height: 100%; box-shadow: 0 3px 10px rgba(0,0,0,0.05); }
.form-box { background-color: #ffffff; border: 2px solid #65a30d; border-radius: 14px; padding: 25px; box-shadow: 0 4px 14px rgba(0,0,0,0.06); }
.stButton button[kind="primary"], .stFormSubmitButton button, .stLinkButton a { background-color: #365314 !important; border: none !important; border-radius: 10px !important; }
.stButton button[kind="primary"] *, .stFormSubmitButton button *, .stLinkButton a * { color: #ffffff !important; font-weight: 600 !important; }
</style>
""", unsafe_allow_html=True)

inst_phone = st.secrets.get("INSTITUTE_PHONE", "+910000000000")
inst_wa = st.secrets.get("INSTITUTE_WHATSAPP", "910000000000")
counselor_email = st.secrets.get("COUNSELOR_EMAIL", "rankrath@example.com")

def send_email_alert(enquiry):
    sender = st.secrets.get("SENDER_EMAIL", "")
    app_pwd = st.secrets.get("SENDER_APP_PASSWORD", "")
    if not sender or not app_pwd or "xxxx" in app_pwd:
        return False
    try:
        body = f"New Admission Enquiry:\nName: {enquiry['name']}\nParent: {enquiry['parent']}\nPhone: {enquiry['phone']}\nEmail: {enquiry['email']}\nClass: {enquiry['student_class']}\nCourse: {enquiry['course']}\nMode: {enquiry['mode']}\nCity: {enquiry['city']}\nMessage: {enquiry['message']}\nTime: {enquiry['time']}"
        msg = MIMEText(body)
        msg["Subject"] = f"New Admission Enquiry: {enquiry['name']} ({enquiry['course']})"
        msg["From"] = sender
        msg["To"] = counselor_email
        with smtplib.SMTP_SSL("https://gmail.com", 465) as server:
            server.login(sender, app_pwd)
            server.sendmail(sender, counselor_email, msg.as_string())
        return True
    except Exception:
        return False

st.title("📝 Admission Enquiry & Academic Counselling")
st.write("Fill in your details below. Our academic counselor will contact you via **Phone & Email** with batch details, fee structure, and scholarship options.")

s1, s2, s3 = st.columns(3)
with s1:
    st.markdown('<div class="step-card"><h4>Step 1: Submit Enquiry</h4><p>Fill out the admission callback form with your target course and class.</p></div>', unsafe_allow_html=True)
with s2:
    st.markdown('<div class="step-card"><h4>Step 2: Counselor Call & Demo</h4><p>Our counselor calls you on your phone & emails the batch brochure + free demo pass.</p></div>', unsafe_allow_html=True)
with s3:
    st.markdown('<div class="step-card"><h4>Step 3: Scholarship & Enrollment</h4><p>Appear for the Scholarship Test (up to 90% fee waiver) and confirm your seat.</p></div>', unsafe_allow_html=True)

st.divider()
col_form, col_desk = st.columns([2, 1])

with col_form:
    st.subheader("📋 Student Admission Callback Form")
    with st.form("allen_style_admission_form", clear_on_submit=True):
        r1c1, r1c2 = st.columns(2)
        s_name = r1c1.text_input("Student Full Name *")
        p_name = r1c2.text_input("Father / Guardian Name *")

        r2c1, r2c2 = st.columns(2)
        s_phone = r2c1.text_input("Student / Parent Mobile Number (10-digit) *", placeholder="e.g., 9876543210")
        s_email = r2c2.text_input("Email Address (For Brochure & Updates) *", placeholder="student@gmail.com")

        r3c1, r3c2 = st.columns(2)
        s_class = r3c1.selectbox("Present Class *", ["Class 8th", "Class 9th", "Class 10th", "Class 11th (Moving)", "Class 12th (Moving)", "12th Passed / Dropper"])
        s_course = r3c2.selectbox("Target Course / Goal *", ["JEE (Main + Advanced)", "NEET-UG (Medical)", "Foundation (Class 8th–10th + Olympiads)", "Scholarship Cum Admission Test"])

        r4c1, r4c2 = st.columns(2)
        s_mode = r4c1.selectbox("Preferred Batch Mode", ["Offline Classroom Program", "Free Demo Class First", "Scholarship Test Registration"])
        s_city = r4c2.text_input("City / Locality", placeholder="e.g., Shivpuri")

        s_msg = st.text_area("Any Specific Question (Optional)", placeholder="Ask about batch timings, hostel/transport, or fee structure...")
        submitted = st.form_submit_button("📞 Request Callback & Email Brochure", use_container_width=True)

        if submitted:
            if not s_name.strip() or not s_phone.strip() or not s_email.strip():
                st.error("⚠️ Please fill in Student Name, Mobile Number, and Email Address.")
            else:
                eq = {"name": s_name.strip(), "parent": p_name.strip(), "phone": s_phone.strip(), "email": s_email.strip(), "student_class": s_class, "course": s_course, "mode": s_mode, "city": s_city.strip(), "message": s_msg.strip(), "time": datetime.now().strftime("%d %b %Y, %I:%M %p")}
                os.makedirs("assets", exist_ok=True)
                eq_file = "assets/enquiries.json"
                all_eq = json.load(open(eq_file)) if os.path.exists(eq_file) else []
                all_eq.insert(0, eq)
                json.dump(all_eq, open(eq_file, "w"), indent=2)
                emailed = send_email_alert(eq)
                st.success(f"✅ Thank you, **{s_name}**! Our counselor will call **{s_phone}** and email **{s_email}** shortly.")
                if emailed:
                    st.info("📧 Instant email notification sent to RANK RATH Admission Desk.")
                wa_text = urllib.parse.quote(f"Hello RANK RATH Career Institute, I submitted an Admission Enquiry.\nName: {s_name}\nClass: {s_class}\nCourse: {s_course}\nPhone: {s_phone}\nEmail: {s_email}")
                st.link_button("💬 Send Details on WhatsApp for Faster Callback", f"https://wa.me{inst_wa}?text={wa_text}", use_container_width=True)

with col_desk:
    st.subheader("☎️ Direct Admission Helpdesk")
    st.markdown(f'<div class="form-box" style="text-align:left;"><h4>Need Immediate Assistance?</h4><p>Speak with our counselors between <b>8:00 AM – 8:00 PM</b>.</p><p><b>📞 Helpline:</b><br>{inst_phone}</p><p><b>📧 Email:</b><br>{counselor_email}</p></div>', unsafe_allow_html=True)
    st.write("")
    st.link_button("📞 Call Admission Desk Now", f"tel:{inst_phone}", use_container_width=True)
    st.link_button("💬 Chat on WhatsApp", f"https://wa.me{inst_wa}", use_container_width=True)

if st.session_state.is_admin:
    st.divider()
    st.subheader("🔓 [Admin] Received Student Enquiries")
    eq_file = "assets/enquiries.json"
    if os.path.exists(eq_file):
        for r in json.load(open(eq_file)):
            with st.expander(f"📌 {r['name']} — {r['course']} ({r['phone']}) • {r['time']}"):
                st.write(f"**Parent:** {r['parent']} | **Class:** {r['student_class']} | **Email:** {r['email']} | **City:** {r['city']}")
                if r["message"]:
                    st.write(f"**Message:** {r['message']}")
                c_call, c_wa = st.columns(2)
                c_call.link_button(f"📞 Call {r['phone']}", f"tel:{r['phone']}", use_container_width=True)
                num = "".join(filter(str.isdigit, r["phone"]))
                if len(num) == 10:
                    num = "91" + num
                reply = urllib.parse.quote(f"Hello {r['name']}, this is RANK RATH Career Institute regarding your {r['course']} enquiry.")
                c_wa.link_button("💬 WhatsApp Student", f"https://wa.me{num}?text={reply}", use_container_width=True)

st.divider()
if st.button("🏠 Back to Main Page", use_container_width=True):
    st.switch_page("main.py")

import streamlit as st

st.set_page_config(page_title="RANK RATH | Scholarship Test", page_icon="🎓", layout="wide")
st.markdown("""
    <style>
    #MainMenu, footer {visibility: hidden;}
    .stApp { background-color: #f9fced; color: #142603; }
    [data-testid="stSidebar"] { background-color: #f1f8d8; }
    [data-testid="stSidebar"] *, [data-testid="stSidebarNav"] span,
    .stTabs [data-baseweb="tab"] p, h1, h2, h3, h4, p, span, label { color: #142603 !important; }
    .stButton button p, .stLinkButton a p { color: #ffffff !important; }
    .box { border: 2px dashed #65a30d; border-radius: 10px; padding: 35px; text-align: center; background-color: #ffffff; color: #142603; margin: 12px 0; }
    </style>
""", unsafe_allow_html=True)

st.title("📌 Scholarship Test")
st.divider()
st.markdown('<div class="box"><h3>Empty Space for Scholarship Test</h3><p>Ready for content</p></div>', unsafe_allow_html=True)

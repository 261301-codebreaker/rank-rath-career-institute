import streamlit as st
import os, re

def render_notes_section(course_name, structure):
    st.subheader(f"📝 {course_name} Study Notes & PDFs")
    
    # 1. If Foundation (has Classes -> Subjects -> Chapters), pick Class first
    if isinstance(next(iter(structure.values())), dict):
        selected_class = st.selectbox("Select Class:", list(structure.keys()), key=f"{course_name}_cls")
        subjects_dict = structure[selected_class]
        prefix = f"{course_name}/{selected_class}"
    else:
        subjects_dict = structure
        prefix = course_name

    # 2. Subject Tabs (e.g., Physics, Chemistry, Maths / Bio / All Subjects)
    subject_tabs = st.tabs(list(subjects_dict.keys()))
    
    for tab, (subject, chapters) in zip(subject_tabs, subjects_dict.items()):
        with tab:
            chapter = st.selectbox(f"Select {subject} Chapter:", chapters, key=f"{prefix}_{subject}_chap")
            
            # Clean folder path to store PDFs permanently
            safe_path = re.sub(r'[^a-zA-Z0-9_/]', '_', f"assets/notes/{prefix}/{subject}/{chapter}")
            os.makedirs(safe_path, exist_ok=True)
            
            # 3. PDF Upload Box for this Chapter
            with st.expander(f"📤 Upload PDF Notes for {chapter}"):
                pdf_file = st.file_uploader("Choose PDF file", type=["pdf"], key=f"up_{safe_path}")
                if pdf_file is not None:
                    file_dest = os.path.join(safe_path, pdf_file.name)
                    with open(file_dest, "wb") as f:
                        f.write(pdf_file.getbuffer())
                    st.success(f"✅ Uploaded **{pdf_file.name}** to {chapter}!")

            # 4. List & Download Uploaded PDFs for Students
            saved_pdfs = [f for f in os.listdir(safe_path) if f.endswith(".pdf")]
            if saved_pdfs:
                st.write(f"**Available Notes ({len(saved_pdfs)}):**")
                for pdf_name in saved_pdfs:
                    full_file = os.path.join(safe_path, pdf_name)
                    col1, col2 = st.columns([4, 1])
                    col1.write(f"📄 {pdf_name}")
                    with open(full_file, "rb") as f:
                        col2.download_button("⬇️ Download", f, file_name=pdf_name, mime="application/pdf", key=f"dl_{full_file}")
            else:
                st.info("No PDF notes uploaded for this chapter yet. Use the upload box above to add one.")

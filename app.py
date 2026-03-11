import streamlit as st
from s3_service import S3Service
from processor import process_docx

s3 = S3Service()

st.title("S3 Document Processing System")

if "show_json" not in st.session_state:
    st.session_state.show_json = False

if "json_data" not in st.session_state:
    st.session_state.json_data = None

if "current_file" not in st.session_state:
    st.session_state.current_file = None


uploaded_file = st.file_uploader("Upload DOCX File", type=["docx"])

if uploaded_file:

    if st.button("Upload"):

        s3.upload_file(uploaded_file)

        st.success("File uploaded to S3")

        st.rerun()


st.divider()

st.subheader("Uploaded Files")

files = s3.list_files()

if not files:

    st.info("No files found")

else:

    for file in files:

        col1, col2, col3, col4 = st.columns([5,1.2,1,2])

        col1.write(file)

        if col2.button("Process", key=f"process_{file}"):

            with st.spinner("Processing document..."):

                process_docx(file, s3)

                st.success("Document processed and JSON uploaded to S3")

        if col3.button("View", key=f"view_{file}"):

            json_data = s3.fetch_json(file)

            st.session_state.json_data = json_data
            st.session_state.current_file = file
            st.session_state.show_json = True

        try:

            json_bytes = s3.download_json(file)

            col4.download_button(
                label="Download JSON",
                data=json_bytes,
                file_name=file.replace(".docx", ".json"),
                mime="application/json",
                key=f"download_{file}"
            )

        except:
            col4.write("No JSON")


if st.session_state.show_json:

    st.divider()

    col1, col2 = st.columns([8,1])

    col1.subheader(f"Extracted JSON: {st.session_state.current_file}")

    if col2.button("Close ❌"):

        st.session_state.show_json = False
        st.session_state.json_data = None
        st.session_state.current_file = None

        st.rerun()

    st.json(st.session_state.json_data)
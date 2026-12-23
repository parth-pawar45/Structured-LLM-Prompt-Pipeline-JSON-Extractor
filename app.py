# AI DOCUMENT EXTRACTOR
# Streamlit Web Application


import json
import streamlit as st

from llm_pipeline import extract_document

# PAGE CONFIGURATION

st.set_page_config(
    page_title="AI Document Extractor",
    page_icon="📄",
    layout="centered"
)



# APPLICATION HEADER

st.title("📄 AI Document Extractor")

st.write(
    "Extract structured information from invoices "
    "and resumes using Google Gemini AI."
)

st.divider()

# DOCUMENT TYPE SELECTION


document_type = st.selectbox(
    "Select Document Type",
    ["Resume", "Invoice"]
)



# DOCUMENT TEXT INPUT

document_text = st.text_area(
    "Enter Your Document Text",
    height=250,
    placeholder="Paste your invoice or resume text here..."
)


# EXTRACTION BUTTON


if st.button("Extract Information", type="primary"):

    if not document_text.strip():

        st.warning("Please enter document text first.")

    else:

        try:
            with st.spinner("AI is analyzing your document..."):

                # Extract information using Gemini.
                result = extract_document(
                    document_type.lower(),
                    document_text
                )

            st.success("Information extracted successfully!")

            # Display extracted JSON.
            st.subheader("Extracted Information")

            st.json(result)

            # Convert result into downloadable JSON.
            json_output = json.dumps(
                result,
                indent=4,
                ensure_ascii=False
            )

            st.download_button(
                label="Download JSON",
                data=json_output,
                file_name=f"{document_type.lower()}_output.json",
                mime="application/json"
            )

        except Exception as error:

            st.error(f"Extraction failed: {error}")


# APPLICATION FOOTER
st.divider()

st.caption("AI Document Extractor | Powered by Google Gemini")

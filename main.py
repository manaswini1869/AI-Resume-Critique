import streamlit as st
import PyPDF2
import os
import io
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="AI Resume Critique", page_icon=":memo:", layout="centered")
st.title("AI RESUME CRITIQUE")
st.markdown("Upload your resume and get AI-powered feedback to enhance it!")

openai_api_key = os.getenv("OPENAI_API_KEY")

uploaded_file = st.file_uploader("Choose your resume (PDF format or TXT format)", type=["pdf", "txt"])

job_role = st.text_area("Optional: Enter the job role you are targeting", "")

analyze = st.button("Analyze Resume")

def extract_text_from_odf(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() + "\n"
    return text


def extract_text_from_pdf(file):
    if uploaded_file.type == "application/pdf":
        return extract_text_from_odf(io.BytesIO(file.read()))
    return file.read().decode("utf-8")

if analyze and uploaded_file:
    try:
        file_content = extract_text_from_pdf(uploaded_file)
        if not file_content.strip():
            st.error("The uploaded file is empty or could not be read.")
            st.stop()

        prompt = f"""
        Please analyse this resume and provide constructive feedback to improve it.
        Focus on Following aspects:
        1. Content clarity and impact
        2. Skills presentation
        3. Experience descriptions
        4. Specific improvements from {job_role if job_role else 'a general job applications'}

        Here is the resume content: {file_content}

        Please provide your analysis in a clear, structured format with specific recommendations."""

        client = OpenAI(api_key=openai_api_key)
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are an expert resume reviewer with years of experience in HR and recruitment."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1500
        )
        st.markdown("### Analysis Results")
        st.markdown(response.choices[0].message.content)
    except Exception as e:
        st.error(f"An error occurred during analysis: {e}")




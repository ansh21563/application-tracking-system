from dotenv import load_dotenv
import streamlit as st
import os
import PyPDF2
from openai import OpenAI

# Load environment variables
load_dotenv()

# OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Function: Extract text from PDF
def extract_text(uploaded_file):
    text = ""
    try:
        reader = PyPDF2.PdfReader(uploaded_file)
        for page in reader.pages:
            if page.extract_text():
                text += page.extract_text()
        return text
    except Exception as e:
        return f"Error reading PDF: {str(e)}"


# Function: Get OpenAI response
def get_openai_response(job_desc, resume_text, prompt):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": f"Job Description:\n{job_desc}\n\nResume:\n{resume_text}"}
            ],
            temperature=0.5
        )
        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"


# Streamlit UI
st.set_page_config(page_title="ATS Resume Expert")
st.header("📄 ATS Resume Analyzer (OpenAI)")

# Inputs
input_text = st.text_area("📌 Job Description")
uploaded_file = st.file_uploader("📂 Upload Resume (PDF)", type=["pdf"])

if uploaded_file:
    st.success("✅ Resume Uploaded Successfully")

# Buttons
submit1 = st.button("🔍 Analyze Resume")
submit2 = st.button("📊 ATS Score")

# Prompts
input_prompt1 = """
You are an experienced Technical HR Manager.
Review the resume against the job description.
Highlight:
- Strengths
- Weaknesses
- Suggestions for improvement
"""

input_prompt2 = """
You are an ATS (Applicant Tracking System).
Analyze the resume and provide:
1. ATS Match Percentage
2. Missing Keywords
3. Profile Summary
4. Final Suggestions
"""

# Button Logic
if submit1:
    if uploaded_file and input_text:
        resume_text = extract_text(uploaded_file)
        response = get_openai_response(input_text, resume_text, input_prompt1)

        st.subheader("📝 Resume Analysis")
        st.write(response)
    else:
        st.warning("⚠️ Please upload resume and enter job description")

elif submit2:
    if uploaded_file and input_text:
        resume_text = extract_text(uploaded_file)
        response = get_openai_response(input_text, resume_text, input_prompt2)

        st.subheader("📊 ATS Report")
        st.write(response)
    else:
        st.warning("⚠️ Please upload resume and enter job description")
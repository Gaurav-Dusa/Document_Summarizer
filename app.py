import streamlit as st
import pdfplumber
import pytesseract
from PIL import Image
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

# Point pytesseract to the Tesseract binary on Windows
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="Document Summary Assistant", layout="centered")
st.title("📄 Document Summary Assistant")
st.write("Upload a PDF or image and get an AI-generated summary.")

uploaded_file = st.file_uploader("Upload a document", type=["pdf", "png", "jpg", "jpeg"])
length = st.radio("Summary length", ["Short", "Medium", "Long"], horizontal=True)


def extract_text_from_pdf(file):
    try:
        text = ""
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n\n"
        return text.strip()
    except Exception as e:
        st.error(f"Couldn't read this PDF: {e}")
        return None


def extract_text_from_image(file):
    try:
        image = Image.open(file)
        text = pytesseract.image_to_string(image)
        return text.strip()
    except Exception as e:
        st.error(f"OCR failed on this image: {e}")
        return None


def summarize_text(text, length):
    length_map = {
        "Short": "in 2-3 concise sentences",
        "Medium": "in one solid paragraph",
        "Long": "in detail, covering all key points, in 3-4 paragraphs"
    }
    prompt = f"""Summarize the following document {length_map[length]}.
Highlight the key points and main ideas clearly.

Document:
{text[:12000]}"""  # crude truncation guard for very long docs

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
        )
        return response.choices[0].message.content
    except Exception as e:
        st.error(f"Summary generation failed: {e}")
        return None


if uploaded_file is not None:
    file_type = uploaded_file.type

    with st.spinner("Extracting text..."):
        if file_type == "application/pdf":
            extracted_text = extract_text_from_pdf(uploaded_file)
        else:
            extracted_text = extract_text_from_image(uploaded_file)

    if extracted_text:
        st.subheader("Extracted Text (preview)")
        st.text_area(
            "",
            extracted_text[:1000] + ("..." if len(extracted_text) > 1000 else ""),
            height=150
        )

        if st.button("Generate Summary"):
            with st.spinner("Generating summary..."):
                summary = summarize_text(extracted_text, length)
            if summary:
                st.subheader("Summary")
                st.success(summary)
    elif extracted_text == "":
        st.warning("No readable text found in this document.")
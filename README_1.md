# Document Summary Assistant

A web app that lets you upload a PDF or a scanned image, extracts the text, and generates an AI-powered summary — short, medium, or long — highlighting the key points.

## Features

- Upload PDFs or images (PNG, JPG, JPEG) via drag-and-drop or file picker
- Text extraction from PDFs (`pdfplumber`) and OCR for scanned images (`pytesseract`)
- AI-generated summaries at three lengths (short / medium / long) via the Groq API
- Loading states during extraction and summarization
- Basic error handling for unreadable files and failed API calls

## Tech Stack

- **Frontend/App:** Streamlit
- **PDF parsing:** pdfplumber
- **OCR:** pytesseract + Tesseract OCR engine
- **Summarization:** Groq API (`openai/gpt-oss-120b`)
- **Config:** python-dotenv for environment variables

## Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd document-summary-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # macOS/Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Tesseract OCR

Download and install the Tesseract OCR engine:
- **Windows:** [UB-Mannheim Tesseract installer](https://github.com/UB-Mannheim/tesseract/wiki)
- **macOS:** `brew install tesseract`
- **Linux:** `sudo apt install tesseract-ocr`

Update the path in `app.py` if needed:
```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

### 5. Set up environment variables

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_groq_api_key_here
```

Get a free API key at [console.groq.com](https://console.groq.com).

### 6. Run the app

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`.

## Architecture

```
User Upload (PDF/Image)
        │
        ▼
  File type check
   ┌────┴────┐
   ▼         ▼
 PDF       Image
   │         │
pdfplumber  pytesseract (OCR)
   │         │
   └────┬────┘
        ▼
  Extracted Text
        │
        ▼
  Groq LLM API (prompt includes desired length)
        │
        ▼
  Displayed Summary
```

The app is stateless — each session processes one document at a time with no persistence layer, keeping the implementation lean for the scope of this assessment.

## Approach (Write-up)

I built this as a single-page Streamlit app to prioritize a working end-to-end pipeline within the time budget, rather than spending hours on custom frontend scaffolding. Streamlit's built-in file uploader, spinners, and layout handle the UI/UX requirements (drag-and-drop, responsiveness, loading states) with minimal code, leaving more time for the actual extraction and summarization logic.

For text extraction, I used `pdfplumber` for PDFs since it preserves paragraph structure well, and `pytesseract` for OCR on scanned images — both are free, well-documented, and reliable for typical document formats.

For summarization, rather than training or hosting a model, I call Groq's free-tier LLM API, which is fast and requires no infrastructure. The prompt is parameterized by the user's chosen length (short/medium/long) and instructed to highlight key points rather than just compress text.

Error handling wraps every extraction and API call so failures (corrupt files, unreadable scans, API issues) surface as clear messages instead of crashing the app. The result is a functional, deployable tool built within the 8-hour constraint.

## Deployment

This app can be deployed for free on [Streamlit Community Cloud](https://share.streamlit.io):

1. Push this repository to GitHub
2. Go to share.streamlit.io and connect your GitHub account
3. Select this repo and `app.py` as the entry point
4. Add `GROQ_API_KEY` as a secret in the app's settings (Settings → Secrets)
5. Deploy — you'll get a public URL to share

## License

MIT

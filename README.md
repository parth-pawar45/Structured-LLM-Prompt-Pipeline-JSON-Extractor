
# AI Document Extractor
### Structured LLM Prompt Pipeline & JSON Extractor

## Project Overview

AI Document Extractor is an AI-powered application that extracts structured information from unstructured invoice and resume text.

The application uses Google Gemini AI to understand document content, extract relevant information, and convert it into structured JSON.

Pydantic is used to validate the extracted data against predefined schemas.

The project provides both a command-line interface and a Streamlit web interface.

## Features

- Extract information from invoices.
- Extract information from resumes.
- Google Gemini AI integration.
- Structured prompt engineering.
- Few-shot prompting.
- Pydantic schema validation.
- JSON output generation.
- Download extracted JSON files.
- Command-line interface.
- Streamlit web application.

## Technologies Used

- Python
- Google Gemini API
- Streamlit
- Pydantic
- Python-dotenv
- JSON

## Project Structure

```text
AI-Document-Extractor/
│
├── sample_data/
│   ├── invoice.txt
│   └── resume.txt
│
├── app.py
├── main.py
├── prompts.py
├── schemas.py
├── llm_pipeline.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## System Architecture

1. User enters invoice or resume text.
2. The application identifies the document type.
3. A structured prompt is generated.
4. Google Gemini AI processes the document.
5. Extracted information is returned in JSON format.
6. Pydantic validates the extracted information.
7. The validated JSON is displayed or downloaded.

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd AI-Document-Extractor
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Gemini API key

Create a `.env` file in the project folder.

Add:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace the placeholder with your own Gemini API key.

## Run the Application

### Streamlit Web Application

```bash
streamlit run app.py
```

### Command-Line Application

```bash
python main.py
```

## Sample Input

### Resume

```text
Name: Amit Patil
Email: amit@example.com
Phone: 9876543210
Skills: Python, SQL, HTML, CSS
Education: BSc Information Technology
Experience: Python Developer Intern
```

## Sample JSON Output

```json
{
    "full_name": "Amit Patil",
    "email": "amit@example.com",
    "phone": "9876543210",
    "skills": [
        "Python",
        "SQL",
        "HTML",
        "CSS"
    ],
    "education": [
        "BSc Information Technology"
    ],
    "experience": [
        "Python Developer Intern"
    ]
}
```

## Future Enhancements

- PDF and DOCX document support.
- Multiple document processing.
- Invoice and resume file uploads.
- Additional document categories.
- Improved extraction accuracy and error handling.

## Author

Parth Pawar

BSc Information Technology Student

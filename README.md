# Insurance Eligibility Verification Automation

An AI-assisted insurance eligibility verification prototype designed to streamline how healthcare practices verify patients' insurance coverage.

## 1. Project Overview

Healthcare practices often spend considerable time manually verifying patients' insurance information before appointments. Staff may need to review insurance cards, enter member details, contact insurance providers, and interpret eligibility responses.

This project explores how OCR, API integrations, and AI can automate parts of that workflow.

The prototype is designed to:

1. Extract insurance information from uploaded insurance cards.
2. Identify and structure important insurance fields.
3. Validate extracted information.
4. Submit eligibility requests through an insurance verification API.
5. Process eligibility responses.
6. Use AI to summarize coverage information in a clear, understandable format.
7. Present verification results through a simple dashboard.

The long-term goal is to demonstrate how an automated verification workflow could integrate with an existing healthcare practice management platform.

## 2. Business Problem

Manual insurance verification can create operational challenges for healthcare practices:

- Time-consuming administrative work.
- Manual data entry and potential transcription errors.
- Delays in confirming patient eligibility.
- Difficulty interpreting standardized insurance responses.
- Limited visibility into verification status.

Automating these steps can help reduce administrative workload and improve the efficiency of patient registration and appointment preparation.

## 3. Proposed Workflow

The prototype follows this workflow:

```text
Insurance Card Upload
        |
        v
Image Preprocessing
        |
        v
OCR Text Extraction
        |
        v
Insurance Information Parsing
        |
        v
Data Validation
        |
        v
Eligibility Verification API
        |
        v
Eligibility Response Processing
        |
        v
AI-Powered Interpretation
        |
        v
Verification Dashboard
```

### Workflow Components

| Component | Purpose |
|---|---|
| Image Upload | Accept an insurance card image |
| OCR | Extract text from the image |
| Information Parser | Identify payer, member ID, group number, and subscriber information |
| Validation | Check extracted fields for missing or invalid values |
| Eligibility API | Submit a verification request |
| Response Processor | Interpret the returned eligibility information |
| AI Interpreter | Summarize coverage details |
| Dashboard | Display verification results |

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | Backend API |
| Streamlit | Interactive dashboard |
| OpenCV | Image preprocessing |
| Tesseract OCR | Text extraction |
| Pillow | Image processing and sample image generation |
| Pydantic | Data validation and structured schemas |
| Stedi API | Insurance eligibility verification sandbox |
| Large Language Models | Interpretation and summarization of eligibility responses |
| Pytest | Automated testing |

## 5. Project Structure

```text
insurance-verification-prototype/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── extraction/
│   │   ├── __init__.py
│   │   ├── ocr.py
│   │   └── parser.py
│   │
│   ├── insurance/
│   │   ├── __init__.py
│   │   ├── stedi_client.py
│   │   └── mock_client.py
│   │
│   ├── ai/
│   │   ├── __init__.py
│   │   └── interpreter.py
│   │
│   └── schemas/
│       ├── __init__.py
│       └── insurance.py
│
├── frontend/
│   └── dashboard.py
│
├── tests/
│   ├── __init__.py
│   ├── create_sample_card.py
│   └── sample_data/
│       └── sample_insurance_card.png
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

Some components are still under development and will be implemented as the project progresses.

## 6. Getting Started

### Prerequisites

Before running the project, install:

- Python
- Tesseract OCR
- Git

### Step 1: Clone the repository

```bash
git clone <REPOSITORY_URL>
cd insurance-verification-prototype
```

### Step 2: Install Tesseract OCR

On macOS, using Homebrew:

```bash
brew install tesseract
```

Verify the installation:

```bash
tesseract --version
```

### Step 3: Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

### Step 4: Install Python dependencies

```bash
python -m pip install --upgrade pip
```

```bash
python -m pip install -r requirements.txt
```

### Step 5: Configure environment variables

Create a local `.env` file based on the example:

```bash
cp .env.example .env
```

Add the required configuration values to `.env` when API integration is implemented.

Never commit API keys or other secrets to GitHub.

### Step 6: Generate a synthetic insurance card

```bash
python tests/create_sample_card.py
```

This generates a sample insurance card under:

```text
tests/sample_data/sample_insurance_card.png
```

### Step 7: Test OCR extraction

```bash
python -c "from app.extraction.ocr import extract_text; print(extract_text('tests/sample_data/sample_insurance_card.png'))"
```

The command should print the text extracted from the synthetic insurance card.

## 7. Development Roadmap

The project is being developed incrementally.

- [x] Create the initial project structure.
- [x] Configure the Python virtual environment.
- [x] Install Tesseract OCR.
- [x] Implement image preprocessing and OCR extraction.
- [x] Generate a synthetic insurance card for testing.
- [ ] Implement insurance information parsing.
- [ ] Define structured insurance data schemas.
- [ ] Implement field validation.
- [ ] Integrate the Stedi eligibility verification sandbox.
- [ ] Implement a mock eligibility verification client.
- [ ] Process eligibility responses.
- [ ] Develop AI-powered coverage interpretation.
- [ ] Build the Streamlit dashboard.
- [ ] Add automated unit and integration tests.
- [ ] Document deployment and integration considerations.

## 8. Security and Data Privacy

This repository is a development prototype.

**Important security considerations:**

- Use synthetic insurance cards and test data only.
- Do not upload real patient insurance cards or protected health information (PHI).
- Do not commit API keys, passwords, or credentials.
- Keep environment variables in `.env`.
- Use `.gitignore` to exclude secrets and sensitive files.

A production implementation would require appropriate HIPAA compliance measures, security controls, access management, encryption, audit logging, and applicable Business Associate Agreements (BAAs).

The prototype does not claim to be HIPAA-compliant or suitable for processing real patient data.

## 9. Project Objectives

This project demonstrates practical applications of:

- Data extraction and image processing.
- Backend API development.
- Healthcare interoperability and eligibility verification.
- Structured data validation.
- AI-powered workflow automation.
- Integration of existing third-party services.
- Software testing and engineering practices.

The emphasis is on building an integration-oriented automation workflow rather than creating an entirely new healthcare management platform.

## 10. Project Status

**Status:** In Development

This is an evolving prototype. Features will be added and documented as each component is implemented.


# NLP Lab Experiments: Regular Expressions System

This repository contains Python-based implementations and a unified Streamlit interactive dashboard for three NLP lab experiments focusing on **Regular Expressions (Regex)**.

## Experiments Overview

### 1. Resume Information Extraction (`resume_extractor.py`)

Extracts critical candidate details from unstructured resume text using regular expressions:

- Candidate Name
- Email Addresses
- Mobile Numbers
- Technical Skills (`Python`, `Java`, `SQL`, `Machine Learning`, `NLP`)
- Years of Experience
- Auto-evaluates eligibility (minimum 2 years of experience and Python skill).

### 2. Product Search System (`product_search.py`)

An e-commerce product search engine featuring flexible matching modes using regular expressions:

- Exact keyword search
- Prefix-based search
- Suffix-based search
- Partial keyword search
- Case-insensitive search
- Search history and match count reports.

### 3. University Registration Validation (`university_registration.py`)

An online student verification system validating institutional details using regex rules:

- Student Register Number (e.g., `REG2024001`, `STU2024-001`, `2024CS001`)
- Institutional Email Address (must end with `.edu`, `.ac.in`, `.edu.in`, `.ac.uk`, `.edu.au`)
- Course Code (e.g., `CS101`, `MATH-201`, `PHY 301`)
- Semester Information (e.g., `1st Semester`, `Sem 1`, `Fall 2024`, `I`)
- Mobile Number (International and local formats)

---

## Getting Started

### Prerequisites

- Python 3.8+

### Setup Instructions

1. **Clone the repository** (or navigate to the project directory):

   ```bash
   cd DSA-0304
   ```

2. **Create a Virtual Environment**:

   ```bash
   python -m venv venv
   ```

3. **Activate the Virtual Environment**:
   - **Windows (PowerShell)**:

     ```powershell
     .\venv\Scripts\Activate.ps1
     ```

   - **Windows (CMD)**:

     ```cmd
     .\venv\Scripts\activate.bat
     ```

   - **macOS/Linux**:

     ```bash
     source venv/bin/activate
     ```

4. **Install Dependencies**:

   ```bash
   pip install streamlit pandas
   ```

### Running the Systems

#### 1. Running the Interactive Streamlit Dashboard (Recommended)

Launch the web interface to test all three systems interactively:

```bash
streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

#### 2. Running Individual Scripts via Terminal

You can also run any script directly to execute pre-defined test cases:

```bash
python resume_extractor.py
python product_search.py
python university_registration.py
```

*(Note: If you run scripts in Windows PowerShell/CMD, set `PYTHONIOENCODING=utf-8` beforehand to display Unicode checkmarks and symbols correctly).*

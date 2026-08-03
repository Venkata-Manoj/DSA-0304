# DSA-0304: Natural Language Processing (NLP) Lab & Assessment Repository

Welcome to the **DSA-0304 Natural Language Processing (NLP)** repository. This codebase contains a comprehensive collection of Python implementations, interactive web dashboards, assessment tasks for Course Outcomes (CO1, CO2), and 26 core NLP lab experiments covering foundational regex processing to state-of-the-art transformer models.

---

## 📁 Repository Structure

```
DSA-0304/
├── CO1/                               # Course Outcome 1 Assessments
│   ├── AT1/                           # Assessment Task 1: Regex Systems
│   │   ├── app.py                     # Streamlit Interactive Dashboard
│   │   ├── resume_extractor.py        # Resume Information Extraction
│   │   ├── product_search.py          # E-Commerce Product Search Engine
│   │   ├── university_registration.py # Student Verification & Registration
│   │   └── DSA03-NLP_CO1_AT1.pdf      # Task Specification Document
│   ├── AT2/                           # Assessment Task 2: History & Evolution
│   │   ├── NLP_Evolution_From_Rules_to_Intelligence.pptx
│   │   └── CO1_AT2.jpeg
│   └── AT3/                           # Assessment Task 3: Automata & Verification
│       ├── dfa_simulator.py           # DFA Simulator Engine
│       ├── text_search_engine.py      # Regex Text Search Engine
│       ├── user_registration.py       # User Registration Validator
│       └── *.png                      # Visualization Screenshots
│
├── CO2/                               # Course Outcome 2 Assessments
│   └── AT1/                           # Assessment Task 1: Morphology & Stemming
│       ├── inflectional.py            # Inflectional Morphology Generator
│       ├── derivational.py            # Derivational Morphology Analyzer
│       ├── finite_state_morph.py      # Finite-State Morphological Parser
│       ├── poeter_stemmer.py          # Porter Stemmer Implementation
│       ├── search_engine_stemmer.py   # Stemmer Integration for Search
│       └── *.png                      # Visualization Screenshots
│
├── Lab-Experiments/                   # 26 Core Hands-on NLP Lab Experiments
│   ├── Exp-1.py                       # Regular Expressions Matching
│   ├── Exp-2.py                       # Finite State Automaton
│   └── ...                            # Exp-3.py to Exp-26.py
│
├── experiments.txt                    # Detailed Index of Lab Experiments
├── requirements.txt                   # Python Dependencies
└── README.md                          # Repository Documentation
```

---

## 🚀 Course Outcome Modules & Assessment Tasks

### Course Outcome 1 (CO1)

#### 🔹 Assessment Task 1 (AT1): Regular Expressions Applications

- **Resume Information Extraction** (`CO1/AT1/resume_extractor.py`): Parses candidate resumes to extract emails, mobile numbers, skills (`Python`, `Java`, `SQL`, `ML`, `NLP`), and years of experience, auto-evaluating job eligibility.
- **Product Search System** (`CO1/AT1/product_search.py`): E-commerce search engine providing exact, prefix, suffix, and partial keyword regex search modes with search history tracking.
- **University Registration Validation** (`CO1/AT1/university_registration.py`): Validates student register numbers, academic email domains (`.edu`, `.ac.in`, etc.), course codes, and contact numbers.
- **Streamlit Web Dashboard** (`CO1/AT1/app.py`): Unified interactive GUI for exploring all AT1 systems.

#### 🔹 Assessment Task 2 (AT2): Evolution of Natural Language Processing

- **Presentation Deck** (`CO1/AT2/NLP_Evolution_From_Rules_to_Intelligence.pptx`): Detailed exploration of the NLP paradigm shift from rule-based systems to modern statistical and deep learning LLMs.

#### 🔹 Assessment Task 3 (AT3): Automata Theory & Input Validation

- **DFA Simulator** (`CO1/AT3/dfa_simulator.py`): Simulates Deterministic Finite Automata for formal language recognition.
- **Text Search Engine** (`CO1/AT3/text_search_engine.py`): Search engine based on finite state automata pattern detection.
- **User Registration Validator** (`CO1/AT3/user_registration.py`): Validates user profile fields against strict formal syntax rules.

---

### Course Outcome 2 (CO2)

#### 🔹 Assessment Task 1 (AT1): Morphological Processing & Stemming

- **Inflectional Morphology Generator** (`CO2/AT1/inflectional.py`): Handles grammatical transformations (tenses, plurals, comparatives).
- **Derivational Morphology Analyzer** (`CO2/AT1/derivational.py`): Analyzes prefix and suffix additions that change word classes or meanings.
- **Finite-State Morphological Parser** (`CO2/AT1/finite_state_morph.py`): FSM implementation for word form analysis and generation.
- **Porter Stemmer Algorithm** (`CO2/AT1/poeter_stemmer.py`): Custom implementation of the classic Porter stemming algorithm.
- **Search Engine Stemmer Integration** (`CO2/AT1/search_engine_stemmer.py`): Integrates morphological stemming into an IR search indexing engine.

---

## 🧪 Index of 26 Core Lab Experiments

| Exp # | Script | NLP Concept / Topic Covered |
| :---: | :--- | :--- |
| **01** | `Lab-Experiments/Exp-1.py` | Regular Expression Pattern Matching & Searching in Python |
| **02** | `Lab-Experiments/Exp-2.py` | Finite State Automaton for Pattern Recognition (matching `ab` suffix) |
| **03** | `Lab-Experiments/Exp-3.py` | Morphological Analysis using NLTK |
| **04** | `Lab-Experiments/Exp-4.py` | Finite-State Machine for Morphological Parsing (Plural Nouns) |
| **05** | `Lab-Experiments/Exp-5.py` | Word Stemming using the Porter Stemmer Algorithm |
| **06** | `Lab-Experiments/Exp-6.py` | N-Gram Language Model for Bigram Text Generation |
| **07** | `Lab-Experiments/Exp-7.py` | Part-of-Speech (POS) Tagging using NLTK |
| **08** | `Lab-Experiments/Exp-8.py` | Stochastic POS Tagging with Probabilistic Models |
| **09** | `Lab-Experiments/Exp-9.py` | Rule-based POS Tagging using Regular Expressions |
| **10** | `Lab-Experiments/Exp-10.py` | Transformation-Based Tagging (Brill Tagging Rules) |
| **11** | `Lab-Experiments/Exp-11.py` | Top-Down Parser for Context-Free Grammars (CFG) |
| **12** | `Lab-Experiments/Exp-12.py` | Earley Parser Implementation for Context-Free Grammars |
| **13** | `Lab-Experiments/Exp-13.py` | Syntactic Parse Tree Generation for Sentences |
| **14** | `Lab-Experiments/Exp-14.py` | Sentence Grammar Agreement Checking via CFG Rules |
| **15** | `Lab-Experiments/Exp-15.py` | Probabilistic Context-Free Grammar (PCFG) Parsing |
| **16** | `Lab-Experiments/Exp-16.py` | Named Entity Recognition (NER) with SpaCy |
| **17** | `Lab-Experiments/Exp-17.py` | Accessing WordNet Lexical Database for Synsets & Meanings |
| **18** | `Lab-Experiments/Exp-18.py` | First-Order Predicate Calculus (FOPC) Logic Parser |
| **19** | `Lab-Experiments/Exp-19.py` | Word Sense Disambiguation using Lesk Algorithm |
| **20** | `Lab-Experiments/Exp-20.py` | Information Retrieval & Document Ranking with TF-IDF |
| **21** | `Lab-Experiments/Exp-21.py` | Syntax-Driven Semantic Analysis & Noun Phrase Meaning Extraction |
| **22** | `Lab-Experiments/Exp-22.py` | Anaphora & Reference Resolution in Text |
| **23** | `Lab-Experiments/Exp-23.py` | Text Coherence & Discourse Evaluation |
| **24** | `Lab-Experiments/Exp-24.py` | Dialog Act Recognition in Conversations |
| **25** | `Lab-Experiments/Exp-25.py` | Prompt-Driven Text Generation using GPT Models |
| **26** | `Lab-Experiments/Exp-26.py` | Machine Translation (EN -> FR) using Hugging Face Transformers |

---

## 🛠️ Setup & Installation

### Prerequisites

- **Python**: Version 3.8 or higher

### Step-by-Step Setup

1. **Clone or navigate to the repository directory**:

   ```bash
   cd DSA-0304
   ```

2. **Create a Python Virtual Environment**:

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

   - **macOS / Linux**:

     ```bash
     source venv/bin/activate
     ```

4. **Install Dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

5. **Download Required NLTK Corpora & SpaCy Language Model**:

   ```bash
   python -c "import nltk; nltk.download('punkt'); nltk.download('wordnet'); nltk.download('averaged_perceptron_tagger')"
   python -m spacy download en_core_web_sm
   ```

---

## 🖥️ How to Run

### 1. Interactive Streamlit Dashboard (CO1/AT1)

Launch the Streamlit web UI to interactively test the regex applications:

```bash
streamlit run CO1/AT1/app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

### 2. Running Assessment Scripts

You can execute individual modules directly from the terminal:

```bash
# CO1 AT1 Scripts
python CO1/AT1/resume_extractor.py
python CO1/AT1/product_search.py
python CO1/AT1/university_registration.py

# CO1 AT3 Scripts
python CO1/AT3/dfa_simulator.py
python CO1/AT3/text_search_engine.py
python CO1/AT3/user_registration.py

# CO2 AT1 Scripts
python CO2/AT1/inflectional.py
python CO2/AT1/derivational.py
python CO2/AT1/finite_state_morph.py
python CO2/AT1/poeter_stemmer.py
python CO2/AT1/search_engine_stemmer.py
```

### 3. Running Lab Experiments

Execute any of the 26 lab experiments individually:

```bash
python Lab-Experiments/Exp-1.py
python Lab-Experiments/Exp-16.py
python Lab-Experiments/Exp-26.py
```

*(Note: On Windows PowerShell/CMD, set `PYTHONIOENCODING=utf-8` if needed to display Unicode characters cleanly).*

---

## 📜 License

This repository is created for academic and instructional purposes under the **DSA-0304 Natural Language Processing** course curriculum.

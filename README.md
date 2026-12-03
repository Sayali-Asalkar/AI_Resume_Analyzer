# AI Resume Analyzer

A Python-based web application that analyzes resumes, identifies technical skills, matches candidates with suitable job roles, and suggests skills to improve.

## About the Project

The AI Resume Analyzer is a simple career assistance tool developed using Python and Streamlit.

The application allows users to upload their resumes in PDF or DOCX format. It extracts the resume content, identifies technical skills, and compares those skills with predefined job role requirements.

Based on the analysis, it displays job matching percentages, matched skills, missing skills, and suggested learning topics.

The main purpose of this project is to help students and freshers understand their current technical skill set and identify areas where they can improve.

## Features

- **Resume Upload:** Upload resumes in PDF and DOCX formats.
- **Text Extraction:** Extract text from uploaded resumes.
- **Skill Detection:** Identify technical skills using a predefined skill dictionary.
- **Job Role Matching:** Compare extracted skills with predefined job requirements.
- **Match Percentage:** Display the percentage of matching skills for different job roles.
- **Missing Skills:** Identify skills that are required but not found in the resume.
- **Learning Roadmap:** Suggest topics and practice projects to improve missing skills.
- **Interactive Dashboard:** View resume analysis results through a Streamlit web interface.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| Pandas / CSV | Dataset handling, where applicable |
| PyPDF | Extracting text from PDF files |
| Python-docx | Extracting text from DOCX files |
| Regular Expressions | Text processing and skill detection |

## Project Structure

```text
AI_Resume_Analyzer/
│
├── app.py
├── resume_parser.py
├── text_cleaner.py
├── skill_extractor.py
├── job_matcher.py
├── roadmap_generator.py
│
├── data/
│   ├── job_roles.csv
│   └── skill_dictionary.csv
│
├── sample_resumes/
│
├── reports/
│
├── tests/
│   └── test_cases.csv
│
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

## Installation and Setup

Follow these steps to run the project on your local system.

### 1. Clone the Repository

```bash
git clone https://github.com/Sayali-Asalkar/AI_Resume_Analyzer.git
```

### 2. Open the Project Folder

```bash
cd AI_Resume_Analyzer
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate
```

### 5. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## How the Application Works

1. The user uploads a resume in PDF or DOCX format.
2. The application extracts text from the uploaded file.
3. The extracted text is cleaned and normalized.
4. Technical skills are identified using the skill dictionary.
5. The detected skills are compared with the requirements of different job roles.
6. Matching percentages and missing skills are calculated.
7. A learning roadmap is generated based on the missing skills.

## Datasets

The project uses two CSV files:

**1. skill_dictionary.csv**

Contains technical skills and their categories, such as Programming, Database, Machine Learning, Tools, and Cloud.

**2. job_roles.csv**

Contains predefined job roles and their required technical skills.

These datasets are used for skill identification and job matching.

## Important Note

The job matching percentage is calculated by comparing the skills found in the resume with the predefined skills required for each job role.

It is an estimated skill match, not a guarantee of job selection or hiring probability.

The current version uses predefined datasets and rule-based skill matching. It does not independently verify a candidate's actual skill proficiency.

## Future Improvements

- Add support for more resume formats.
- Improve skill extraction using Natural Language Processing (NLP).
- Add more job roles and technical skills.
- Include resume quality suggestions.
- Add resume scoring based on additional criteria.
- Integrate live job listings through suitable APIs.

## Project Purpose

This project was developed as a practical implementation of Python programming, text processing, data handling, and web application development.

It aims to provide students and freshers with a simple way to analyze their technical skills and explore suitable career paths.
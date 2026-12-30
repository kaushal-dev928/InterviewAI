# InterviewAI 🎯

**AI-Powered Interview Preparation Platform**

InterviewAI is an AI-powered interview preparation platform designed to help candidates practice interviews through multiple AI interviewer roles, receive answer evaluations, and track their interview performance.

Instead of a traditional chatbot experience, InterviewAI follows a structured interview workflow involving HR, Technical, and Manager interview agents.

## 🚀 Key Features

- **Resume Analysis:** Extract and analyze information from uploaded PDF resumes.
- **Job Description Matching:** Compare candidate skills and projects with job requirements.
- **Multiple AI Interviewers:** Generate questions for HR, Technical, and Manager interview rounds.
- **Interview Workflow:** Generate structured interview questions using LangGraph.
- **Interview Sessions:** Create, save, and reopen interview sessions.
- **Answer Evaluation:** Evaluate candidate answers and provide scores, strengths, improvements, and suggested answers.
- **Interview Reports:** Track overall performance and individual interviewer scores.
- **Evaluation History:** Retrieve evaluated answers with filtering, pagination, and sorting.
- **Progress Tracking:** Monitor completed evaluations and pending questions.

## 🛠️ Tech Stack

| Component | Technologies |
|---|---|
| Frontend | React.js, Vite |
| Backend | Node.js, Express.js |
| AI Service | Python, FastAPI |
| AI Model | Google Gemini |
| AI Frameworks | LangChain, LangGraph |
| Database | PostgreSQL |
| Data Validation | Pydantic |
| API Testing | Swagger UI, Postman |
| Version Control | Git, GitHub |

## 🏗️ Project Architecture

```text
InterviewAI/
│
├── frontend/
│   └── React + Vite application
│
├── backend/
│   └── Node.js + Express API
│
├── ai-service/
│   ├── app/
│   │   ├── api/
│   │   ├── schemas/
│   │   └── services/
│   └── Python FastAPI application
│
├── .gitignore
└── README.md
```

### AI Interview Workflow

```text
Resume Upload
     |
     v
Resume Analysis
     |
     v
Job Description Matching
     |
     v
Interview Session
     |
     v
+----------------------+
|   HR Interview Agent |
| Technical Agent      |
| Manager Agent        |
+----------------------+
     |
     v
Answer Evaluation
     |
     v
Performance Report
```

## ⚙️ Getting Started

### Prerequisites

- Python
- Node.js and npm
- PostgreSQL
- Google Gemini API key
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/kaushal-dev928/InterviewAI.git

cd InterviewAI
```

### 2. Setup AI Service

```bash
cd ai-service

python -m venv venv
```

Activate the virtual environment.

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the environment variables using your `.env.example` file.

Start the FastAPI service using the project's configured entry point.

### 3. Access API Documentation

Once the AI service is running:

```text
http://localhost:8001/docs
```

Swagger UI provides interactive API documentation and endpoint testing.

### 4. Setup Backend and Frontend

Install dependencies inside the respective `backend` and `frontend` directories:

```bash
npm install
```

Use the scripts defined in each directory's `package.json` to start the applications.

## 📊 Interview Evaluation

InterviewAI evaluates candidate answers and provides:

- Answer score
- Strengths
- Areas for improvement
- Suggested answer
- Agent-wise performance
- Overall average score
- Highest and lowest scores
- Evaluation progress

## 🔐 Environment Variables

Create local `.env` files using the provided `.env.example` templates.

Add your own credentials and API keys. Never commit real API keys, database passwords, or other secrets to GitHub.

## 🎯 Project Goal

The goal of InterviewAI is to make interview preparation more structured and practical by combining AI-powered question generation, answer evaluation, and performance analytics in one platform.

## 👨‍💻 Developer

**Kaushal Ghongade**

- GitHub: [kaushal-dev928](https://github.com/kaushal-dev928)
- Project Repository: [InterviewAI](https://github.com/kaushal-dev928/InterviewAI)

---

⭐ If you find this project interesting, consider giving it a star!
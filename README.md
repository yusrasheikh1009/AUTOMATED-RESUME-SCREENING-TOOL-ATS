# 📄 Automated Resume Screening Tool (ATS System)

## 📌 Overview
This project is an AI-powered Automated Resume Screening System built using Python and NLP techniques. It simulates a real Applicant Tracking System (ATS) used in companies to automatically analyze, rank, and shortlist candidates based on how well their resumes match a job description. The system extracts text from resumes, processes skills and experience, compares them with job requirements, and generates a match score with improvement suggestions. It helps recruiters reduce manual screening effort and speeds up the hiring process.

## 🚀 Key Features
📄 Resume upload and text extraction  
💼 Job description selection system  
🧠 AI-based resume–job matching using NLP  
📊 Match score percentage generation  
📈 Visual skill coverage analysis  
❌ Missing skill detection  
🎯 Shortlist / Reject decision system  
🚀 Improvement suggestions for candidates  
🎨 Modern Streamlit dashboard UI  
📁 Multi-resume evaluation support  

## 🔄 System Workflow
Resume Input → Text Extraction → Cleaning → Job Description Loading → NLP Matching → Similarity Scoring → Skill Gap Analysis → Final ATS Score → Shortlist Decision → Visualization Output  

## 🧠 Tech Stack
Python, Streamlit, Pandas, Scikit-learn, NLP, TF-IDF, Cosine Similarity, Plotly, Regex, OS module  

## 📊 Dashboard Features
📄 Resume viewer panel  
💼 Job description viewer panel  
📊 ATS match score display  
📈 Skill coverage donut chart  
❌ Missing skills section  
🎯 Shortlist / rejection status  
🚀 AI-based improvement suggestions  
🎨 Glassmorphism UI design  

## 🧠 Core Functionality
Resume Processing: Extracts text from resumes, cleans and normalizes content, identifies skills and experience keywords.  
Job Description Processing: Loads required skills, extracts job requirements, converts text into analyzable format.  
Matching Engine: TF-IDF vectorization, cosine similarity scoring, skill overlap calculation, final weighted ATS score.  
Output System: Match percentage generation, skill gap detection, shortlist decision, visual analytics dashboard.  

## 📁 PROJECT STRUCTURE
Automated-Resume-Screening-Tool/
│
├── app.py
├── requirements.txt
├── README.md
│
├── resumes/
│   ├── resume1.txt
│   ├── resume2.txt
│   └── resume20.txt
│
├── job_descriptions/
│   ├── data_analyst.txt
│   ├── python_developer.txt
│   ├── ml_engineer.txt
│   ├── frontend_developer.txt
│   └── backend_developer.txt
│
├── src/
│   ├── extractor.py
│   ├── cleaner.py
│   ├── matcher.py
│   ├── scorer.py
│   └── improvements.py
│
├── outputs/
│   └── reports
│
└── images/
    └── screenshots

## 📸 Screenshots

📊 ATS Dashboard Overview  
![Dashboard](images/dashboard.png)

📄 Resume vs Job Description View  
![Comparison](images/resume_vs_jd.png)

📈 Skill Coverage Analysis (Donut Chart)  
![Skill Chart](images/skill_coverage.png)

❌ Missing Skills Report  
![Missing Skills](images/missing_skills.png)

🎯 Shortlist Decision Output  
![Result](images/shortlist_output.png)

📁 Project Folder Structure  
![Structure](images/folder_structure.png)

## 🖥️ How to Run
pip install streamlit pandas scikit-learn plotly  
streamlit run app.py  
Open browser: http://localhost:8501  

## 🎯 Conclusion
This project demonstrates a real-world AI-powered ATS system used for automated resume screening. It showcases skills in Natural Language Processing (NLP), Machine Learning (TF-IDF, Cosine Similarity), data processing, feature extraction, Streamlit dashboard development, and real-world HR Tech simulation. It is a strong portfolio project for internships and AI/Data Science roles.

## 👩‍💻 Author
Yusra Sheikh Ashfaq 
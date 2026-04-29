# 🤖 AI Workflow Automation System (FastAPI + ML)

This project is developed as part of the Calder AI/ML Internship selection process.

---

## 🚀 Project Overview
The AI Workflow Automation System is designed to automate a real-world workflow using AI-based decision-making.

The system processes input data (email text), applies machine learning classification, and generates structured outputs along with automated actions using a FastAPI-based architecture.

---

## 🎯 Objective
- Design an end-to-end AI workflow (input → processing → output)
- Implement ML-based decision-making
- Build a structured API using FastAPI
- Include logging and error handling

---

## 🔄 Workflow Architecture
# AI-Workflow-Automation-System

User Input (Email Text)
↓
Preprocessing (Text Cleaning)
↓
AI Classification (ML Model)
↓
Decision Logic
↓
Action Generation
↓
Structured Output (JSON Response)


---

## ✨ Features
- 🧠 Machine Learning-based email classification
- 📊 Categories: Inquiry, Complaint, Feedback
- ⚡ FastAPI-based REST API
- 📦 Structured JSON output
- 📝 Logging of processed requests
- ⚠️ Error handling for robust execution



## 🛠️ Technologies Used
- Python
- FastAPI (API framework)
- Scikit-learn (ML model)
  - TF-IDF Vectorizer
  - Logistic Regression
- Logging module



## 📂 Project Structure

ai_workflow/
│── src/
│ ├── classifier.py
│ ├── processor.py
│── app.py
│── requirements.txt
│── README.md

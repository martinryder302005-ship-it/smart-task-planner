# 🧠 Smart Task Planner (Offline Version)

**Objective:**  
Break user goals into actionable tasks with timelines **without using any AI API**.

---

## 🚀 Features
- Works fully offline — no OpenAI or external API
- User inputs a goal (e.g., "Build an app in 3 weeks")
- Automatically:
  - Extracts duration
  - Generates standard project phases
  - Distributes estimated days across tasks
  - Shows dependencies flow

---

## 🧩 Tech Stack
- **Backend:** FastAPI (Python)
- **Frontend:** HTML + Jinja Templates
- **No external API required**

---

## ⚙️ Setup Instructions

### 1. Install dependencies
```bash
pip install fastapi uvicorn jinja2
uvicorn main:app --reload
Go to → http://127.0.0.1:8000
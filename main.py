# main.py
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import re
import random

app = FastAPI(title="Smart Task Planner (Offline)")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "plan": None})

@app.post("/generate", response_class=HTMLResponse)
def generate_plan(request: Request, goal: str = Form(...)):
    plan = create_task_plan(goal)
    return templates.TemplateResponse("index.html", {"request": request, "plan": plan, "goal": goal})

def create_task_plan(goal: str):
    """
    Simple rule-based planner without AI API.
    """
    keywords = re.findall(r'\b\w+\b', goal.lower())
    duration_match = re.search(r'(\d+)\s*(day|week|month)', goal.lower())
    
    total_days = 14
    if duration_match:
        num = int(duration_match.group(1))
        unit = duration_match.group(2)
        if "week" in unit:
            total_days = num * 7
        elif "month" in unit:
            total_days = num * 30
        elif "day" in unit:
            total_days = num
    
    # Basic step templates
    steps = [
        "Requirement Gathering",
        "Planning & Scheduling",
        "Design Phase",
        "Development/Implementation",
        "Testing & Debugging",
        "Deployment/Delivery",
        "Feedback & Improvement"
    ]
    
    days_allocated = distribute_days(total_days, len(steps))
    
    # Build plan text
    plan_text = []
    current_day = 1
    for step, days in zip(steps, days_allocated):
        plan_text.append(f"{step} ({current_day}–{current_day + days - 1})")
        current_day += days
    
    dependencies = " → ".join(steps)
    return {
        "goal": goal,
        "total_days": total_days,
        "tasks": plan_text,
        "dependencies": dependencies
    }

def distribute_days(total_days, num_tasks):
    """Distribute total days among tasks roughly evenly"""
    base = total_days // num_tasks
    remainder = total_days % num_tasks
    days = [base + (1 if i < remainder else 0) for i in range(num_tasks)]
    random.shuffle(days)
    return days

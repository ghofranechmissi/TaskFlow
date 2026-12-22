# TaskFlow - Smart Task Manager

A small Kanban task manager built with Python, Flask and Redis.

## Features
- Add and delete tasks
- Set a priority: High, Medium or Low
- Move tasks between To Do, In Progress and Done

## Redis data structures
- **Hash** (`task:<id>`): stores the task details
- **Sorted Set** (`tasks:priority`): orders tasks by priority

## How to run (Windows)
1. Start Docker Desktop, then run Redis:
   `docker run -d --name redis-tp10 -p 6379:6379 redis`
   (if the container already exists: `docker start redis-tp10`)
2. Create and activate a virtual environment:
   `python -m venv .venv`
   `.venv\Scripts\activate`
3. Install the packages:
   `pip install -r requirements.txt`
4. Start the app:
   `python app.py`
5. Open http://127.0.0.1:5000
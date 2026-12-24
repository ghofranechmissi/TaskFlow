# TaskFlow

A simple Kanban task manager built with Flask and Redis. Create tasks, set their priority, and move them from **To Do** to **In Progress** to **Done**.

## Features

- Add, edit, move and delete tasks
- Three columns with a task count for each
- High, Medium and Low priorities
- Confirmation popup before a task is deleted
- Feedback messages after creating or deleting a task
- Responsive layout for desktop, tablet and phone

## Built with

- Python and Flask
- Redis for storing tasks
- HTML (Jinja templates), CSS and JavaScript

## Getting started

You need Python 3 and a running Redis server. The Redis connection is set up in `redis_client.py`.

1. Open a terminal in the project folder and create a virtual environment:

   ```bash
   python -m venv .venv
   ```

2. Activate it:

   ```bash
   # Windows
   .venv\Scripts\activate

   # macOS / Linux
   source .venv/bin/activate
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   flask run
   ```

5. Open <http://127.0.0.1:5000> in your browser.

## Project structure

```text
TaskFlow/
├── app.py                 # Flask routes
├── redis_client.py        # Redis connection
├── requirements.txt       # Python dependencies
├── static/
│   ├── css/               # Styles, split by purpose
│   └── js/main.js         # Forms, delete popup, messages
└── templates/
    ├── index.html         # Main page
    └── partials/          # Reusable pieces of the page
```
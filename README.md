# TaskFlow

A simple Kanban task manager built with Flask and Redis.

![TaskFlow board](docs/screenshot.png)

## Features

- Create, edit and delete tasks
- Move tasks through **To Do**, **In Progress** and **Done**
- Set a priority (High, Medium or Low); each column is sorted by priority
- Confirmation before a task is deleted
- Feedback messages after each change
- Works on desktop, tablet and phone

## Built with

- Python and Flask
- Redis, running in Docker
- HTML, CSS and JavaScript

## Getting started

You need [Python 3](https://www.python.org/downloads/) and
[Docker](https://www.docker.com/).

Run these commands in the project folder.

**1. Start Redis**

```bash
docker run -d --name taskflow-redis -p 6379:6379 redis
```

If you already created this container, use `docker start taskflow-redis`.

**2. Create and activate a virtual environment**

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**3. Install the packages**

```bash
pip install -r requirements.txt
```

**4. Run the app**

```bash
python app.py
```

Open <http://127.0.0.1:5000> in your browser.

## Configuration

| Variable | Purpose |
|---|---|
| `SECRET_KEY` | Signs the session used by feedback messages. A development value is used if it is not set. |

The app runs in Flask's debug mode, which is for local development only. Before
putting it online, set your own `SECRET_KEY` and turn debug mode off.

## How data is stored in Redis

| Key | Type | Contents |
|---|---|---|
| `task:<id>` | Hash | Title, description, priority and status |
| `tasks:priority` | Sorted set | Task IDs, scored by priority (High = 1, Medium = 2, Low = 3) |

## Project structure

```
TaskFlow/
├── app.py                      routes Flask et commandes Redis
├── redis_client.py             connexion à Redis (localhost:6379)
├── requirements.txt            flask, redis
├── README.md                   installation et utilisation
├── docs/                       capture du README
├── templates/
│   ├── index.html              page principale, les 3 colonnes
│   └── partials/
│       ├── _add_task_form.html     formulaire de création
│       ├── _task_card.html         carte d'une tâche et modification
│       ├── _delete_dialog.html     confirmation de suppression
│       └── _messages.html          messages de succès ou d'erreur
└── static/
    ├── css/                    base, layout, components, board, responsive
    └── js/main.js              formulaires, suppression, messages
```

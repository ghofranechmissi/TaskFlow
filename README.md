# TaskFlow

A simple Kanban task manager built with Flask and Redis.

![TaskFlow board](docs/screenshot.png)

## Features

- Create, edit and delete tasks
- Move tasks through **To Do**, **In Progress** and **Done**
- Set a priority (High, Medium or Low); each column is sorted by priority
- Give each task a category (Study, Work, Personal or Project) and filter the board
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
| `task:<id>` | Hash | Title, description, priority, category and status |
| `tasks:priority` | Sorted set | Task IDs, scored by priority (High = 1, Medium = 2, Low = 3) |
| `tasks:category:<name>` | Set | IDs of the tasks in that category |

## Project structure

```
TaskFlow/
├── app.py                          Routes and task logic
├── redis_client.py                 Redis connection
├── requirements.txt                Python packages
├── README.md                       Project guide
├── .gitignore                      Files Git ignores
├── .gitattributes                  Git settings
├── docs/
│   └── screenshot.png              README screenshot
├── static/
│   ├── css/
│   │   ├── base.css                Colors and basic styles
│   │   ├── layout.css              Page layout and header
│   │   ├── components.css          Buttons, forms, messages, dialog
│   │   ├── board.css               Columns, cards, categories
│   │   └── responsive.css          Tablet and phone
│   └── js/
│       └── main.js                 Forms, delete dialog, messages
└── templates/
    ├── index.html                  Main page
    └── partials/
        ├── _add_task_form.html     Form to create a task
        ├── _category_icon.html     Icon of each category
        ├── _delete_dialog.html     Delete confirmation
        ├── _messages.html          Feedback messages
        └── _task_card.html         Task card and edit form
```
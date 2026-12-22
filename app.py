
from flask import Flask, render_template, request, redirect, url_for
from redis_client import r
import uuid

app = Flask(__name__)

PRIORITY_SCORES = {
    "High": 1,
    "Medium": 2,
    "Low": 3
}

STATUSES = ["To Do", "In Progress", "Done"]


@app.route("/")
def index():
    task_ids = r.zrange("tasks:priority", 0, -1)

    columns = {
        "To Do": [],
        "In Progress": [],
        "Done": []
    }

    for task_id in task_ids:
        task = r.hgetall(f"task:{task_id}")

        if not task:
            continue

        # Support tasks created with the previous version
        old_status = task.get("status", "To Do")

        if old_status == "Pending":
            status = "To Do"
        elif old_status == "Completed":
            status = "Done"
        else:
            status = old_status

        if status not in STATUSES:
            status = "To Do"

        # Update old status format in Redis
        if old_status != status:
            r.hset(f"task:{task_id}", "status", status)

        task["id"] = task_id
        task["status"] = status

        columns[status].append(task)

    return render_template("index.html", columns=columns)


@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    priority = request.form.get("priority", "Medium")

    if not title or priority not in PRIORITY_SCORES:
        return redirect(url_for("index"))

    task_id = uuid.uuid4().hex[:8]

    # Redis Hash: store task information
    r.hset(
        f"task:{task_id}",
        mapping={
            "title": title,
            "description": description,
            "priority": priority,
            "status": "To Do"
        }
    )

    # Redis Sorted Set: organize tasks by priority
    r.zadd(
        "tasks:priority",
        {task_id: PRIORITY_SCORES[priority]}
    )

    return redirect(url_for("index"))


@app.route("/move/<task_id>", methods=["POST"])
def move_task(task_id):
    key = f"task:{task_id}"

    if r.exists(key):
        current_status = r.hget(key, "status")

        if current_status in STATUSES:
            current_index = STATUSES.index(current_status)
            next_index = (current_index + 1) % len(STATUSES)

            new_status = STATUSES[next_index]

            r.hset(key, "status", new_status)

    return redirect(url_for("index"))


@app.route("/delete/<task_id>", methods=["POST"])
def delete_task(task_id):
    r.delete(f"task:{task_id}")
    r.zrem("tasks:priority", task_id)

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)

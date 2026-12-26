import os
import uuid

from flask import Flask, flash, redirect, render_template, request, url_for

from redis_client import r

app = Flask(__name__)

# Flask needs a secret key to use flash() messages.
# Set the SECRET_KEY environment variable before putting the app online.
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-secret-key")


# =====================================
# CONFIGURATION
# =====================================

PRIORITY_SCORES = {
    "High": 1,
    "Medium": 2,
    "Low": 3
}

STATUSES = ["To Do", "In Progress", "Done"]

CATEGORIES = ["Study", "Work", "Personal", "Project"]


# Go back to the board and keep the category filter
def back_to_board():
    return redirect(url_for("index", category=request.args.get("category")))


# =====================================
# HOME PAGE
# =====================================

@app.route("/")
def index():

    task_ids = r.zrange("tasks:priority", 0, -1)

    # Keep only the tasks of the selected category (Redis Set)
    selected = request.args.get("category")

    if selected in CATEGORIES:
        ids_in_category = r.smembers(f"tasks:category:{selected}")
        task_ids = [i for i in task_ids if i in ids_in_category]
    else:
        selected = None

    # Number of tasks in each category
    category_counts = {
        category: r.scard(f"tasks:category:{category}")
        for category in CATEGORIES
    }

    columns = {
        "To Do": [],
        "In Progress": [],
        "Done": []
    }

    for task_id in task_ids:

        key = f"task:{task_id}"
        task = r.hgetall(key)

        if not task:
            continue

        # Support previous status names
        old_status = task.get("status", "To Do")

        status_mapping = {
            "Pending": "To Do",
            "Completed": "Done"
        }

        status = status_mapping.get(old_status, old_status)

        if status not in STATUSES:
            status = "To Do"

        # Update old status format
        if old_status != status:
            r.hset(key, "status", status)

        task["id"] = task_id
        task["status"] = status

        columns[status].append(task)

    return render_template(
        "index.html",
        columns=columns,
        categories=CATEGORIES,
        category_counts=category_counts,
        all_count=r.zcard("tasks:priority"),
        selected=selected
    )


# =====================================
# CREATE TASK
# =====================================

@app.route("/add", methods=["POST"])
def add_task():

    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    priority = request.form.get("priority", "Medium")
    category = request.form.get("category")

    if (not title or priority not in PRIORITY_SCORES
            or category not in CATEGORIES):
        flash("Please enter a title, a priority and a category.", "error")
        return back_to_board()

    task_id = uuid.uuid4().hex[:8]

    # Store task information in a Redis Hash
    r.hset(
        f"task:{task_id}",
        mapping={
            "title": title,
            "description": description,
            "priority": priority,
            "category": category,
            "status": "To Do"
        }
    )

    # Store task ID and priority score in a Sorted Set
    r.zadd(
        "tasks:priority",
        {task_id: PRIORITY_SCORES[priority]}
    )

    # Add the task ID to the Set of its category
    r.sadd(f"tasks:category:{category}", task_id)

    flash("Task created", "success")

    return redirect(url_for("index"))


# =====================================
# UPDATE TASK
# =====================================

@app.route("/edit/<task_id>", methods=["POST"])
def edit_task(task_id):

    key = f"task:{task_id}"

    if not r.exists(key):
        flash("That task no longer exists.", "error")
        return back_to_board()

    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    priority = request.form.get("priority", "Medium")
    category = request.form.get("category")

    if (not title or priority not in PRIORITY_SCORES
            or category not in CATEGORIES):
        flash("Please enter a title, a priority and a category.", "error")
        return back_to_board()

    old_category = r.hget(key, "category")

    # Update task information in the Redis Hash
    r.hset(
        key,
        mapping={
            "title": title,
            "description": description,
            "priority": priority,
            "category": category
        }
    )

    # Update priority score in the Sorted Set
    r.zadd(
        "tasks:priority",
        {task_id: PRIORITY_SCORES[priority]}
    )

    # Move the task ID to the Set of its new category
    if old_category != category:
        r.srem(f"tasks:category:{old_category}", task_id)

    r.sadd(f"tasks:category:{category}", task_id)

    flash("Task updated", "success")

    return back_to_board()


# =====================================
# MOVE TASK
# =====================================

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

    return back_to_board()


# =====================================
# DELETE TASK
# =====================================

@app.route("/delete/<task_id>", methods=["POST"])
def delete_task(task_id):

    category = r.hget(f"task:{task_id}", "category")

    deleted = r.delete(f"task:{task_id}")
    r.zrem("tasks:priority", task_id)
    r.srem(f"tasks:category:{category}", task_id)

    if deleted:
        flash("Task deleted", "success")

    return back_to_board()


# =====================================
# RUN APPLICATION
# =====================================

if __name__ == "__main__":
    app.run(debug=True)

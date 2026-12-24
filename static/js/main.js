// Show or hide the Add Task form
function toggleForm() {

    const form = document.getElementById("addTaskForm");
    const button = document.getElementById("toggleFormButton");

    const isOpening = form.hidden;

    form.hidden = !isOpening;

    document.getElementById("buttonText").textContent =
        isOpening ? "Close" : "Add Task";

    document.getElementById("buttonIcon").textContent =
        isOpening ? "✕" : "+";

    button.setAttribute("aria-expanded", isOpening);

    if (isOpening) {
        document.getElementById("title").focus();
    }

}


// Show or hide an individual Edit Task form
function toggleEditForm(taskId) {

    const form = document.getElementById(`editForm-${taskId}`);

    form.hidden = !form.hidden;

    if (!form.hidden) {
        form.querySelector('input[name="title"]').focus();
    }

}

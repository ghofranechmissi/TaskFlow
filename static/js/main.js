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


// Ask for confirmation before deleting a task
const deleteDialog = document.getElementById("deleteDialog");
let formToDelete = null;

document.querySelectorAll(".delete-form").forEach((form) => {

    form.addEventListener("submit", (event) => {

        event.preventDefault();

        formToDelete = form;
        document.getElementById("deleteTaskName").textContent =
            form.dataset.taskTitle;

        deleteDialog.showModal();

    });

});

document.getElementById("cancelDelete").addEventListener("click", () => {
    deleteDialog.close();
});

document.getElementById("confirmDelete").addEventListener("click", () => {
    formToDelete.submit();
});

// Close the dialog when the dark background is clicked
deleteDialog.addEventListener("click", (event) => {

    const box = deleteDialog.getBoundingClientRect();

    const clickedInside =
        event.clientX >= box.left && event.clientX <= box.right &&
        event.clientY >= box.top && event.clientY <= box.bottom;

    // Keyboard "clicks" on a button have no position, so check the target too
    if (event.target === deleteDialog && !clickedInside) {
        deleteDialog.close();
    }

});


// Feedback messages: close button, and hide success messages after 4 seconds
document.querySelectorAll(".message").forEach((message) => {

    message.querySelector(".message-close").addEventListener("click", () => {
        message.remove();
    });

    if (message.classList.contains("success")) {
        setTimeout(() => message.remove(), 4000);
    }

});

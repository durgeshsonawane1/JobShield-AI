
const jobForm = document.getElementById("jobForm");
const submitButton = document.getElementById("submitButton");

if (jobForm && submitButton) {

    jobForm.addEventListener("submit", function () {

        submitButton.disabled = true;
        submitButton.innerHTML = "Analysing Advertisement...";

    });

}

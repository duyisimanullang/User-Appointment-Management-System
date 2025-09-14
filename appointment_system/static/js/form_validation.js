document.addEventListener('DOMContentLoaded', function () {
    const form = document.querySelector('form');
    if (!form) return;

    const titleInput = form.querySelector('input[name="title"]');
    const startDateInput = form.querySelector('input[name="start_date"]');
    const startTimeInput = form.querySelector('input[name="start_time"]');
    const endDateInput = form.querySelector('input[name="end_date"]');
    const endTimeInput = form.querySelector('input[name="end_time"]');
    const participantsInputs = form.querySelectorAll('input[name="participants"]');

    function showError(input, message) {
        let errorElem = input.nextElementSibling;
        if (!errorElem || !errorElem.classList.contains('error-message')) {
            errorElem = document.createElement('div');
            errorElem.classList.add('error-message');
            errorElem.style.color = 'red';
            input.parentNode.insertBefore(errorElem, input.nextSibling);
        }
        errorElem.textContent = message;
    }

    function clearError(input) {
        let errorElem = input.nextElementSibling;
        if (errorElem && errorElem.classList.contains('error-message')) {
            errorElem.textContent = '';
        }
    }

    function validateTitle() {
        if (!titleInput.value.trim()) {
            showError(titleInput, 'Title is required.');
            return false;
        }
        clearError(titleInput);
        return true;
    }

    function validateDateTime() {
        if (!startDateInput.value) {
            showError(startDateInput, 'Start date is required.');
            return false;
        }
        if (!startTimeInput.value) {
            showError(startTimeInput, 'Start time is required.');
            return false;
        }
        if (!endDateInput.value) {
            showError(endDateInput, 'End date is required.');
            return false;
        }
        if (!endTimeInput.value) {
            showError(endTimeInput, 'End time is required.');
            return false;
        }
        const startDateTime = new Date(startDateInput.value + 'T' + startTimeInput.value);
        const endDateTime = new Date(endDateInput.value + 'T' + endTimeInput.value);
        if (startDateTime >= endDateTime) {
            showError(endTimeInput, 'End time must be after start time.');
            return false;
        }
        clearError(startDateInput);
        clearError(startTimeInput);
        clearError(endDateInput);
        clearError(endTimeInput);
        return true;
    }

    function validateParticipants() {
        let checked = false;
        participantsInputs.forEach(input => {
            if (input.checked) checked = true;
        });
        if (!checked) {
            showError(participantsInputs[0].parentNode, 'Please select at least one participant.');
            return false;
        }
        clearError(participantsInputs[0].parentNode);
        return true;
    }

    titleInput.addEventListener('input', validateTitle);
    startDateInput.addEventListener('input', validateDateTime);
    startTimeInput.addEventListener('input', validateDateTime);
    endDateInput.addEventListener('input', validateDateTime);
    endTimeInput.addEventListener('input', validateDateTime);
    participantsInputs.forEach(input => input.addEventListener('change', validateParticipants));

    form.addEventListener('submit', function (e) {
        let valid = true;
        if (!validateTitle()) valid = false;
        if (!validateDateTime()) valid = false;
        if (!validateParticipants()) valid = false;

        if (!valid) {
            e.preventDefault();
        }
    });
});

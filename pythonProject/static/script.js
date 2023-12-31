document.addEventListener('DOMContentLoaded', function() {
    var lastSelectedForm = localStorage.getItem('selectedForm') || 'form1';
    showForm(lastSelectedForm); // Use the last selected form or default to 'form1'
    document.getElementById("formSelector").value = lastSelectedForm; // Update dropdown
    
    var form = document.getElementById('recommendation-form');
    form.onsubmit = function(e) {
        e.preventDefault();
        alert('Form submitted. Replace this alert with actual form handling.');
    };
});
function showForm(defaultFormId) {
    var selectedForm = defaultFormId || document.getElementById("formSelector").value;
    localStorage.setItem('selectedForm', selectedForm); // Save to localStorage

    var forms = ["form1", "form2", "form3"];

    forms.forEach(function(form) {
        document.getElementById(form).style.display = "none";
    });

    if (selectedForm) {
        document.getElementById(selectedForm).style.display = "block";
    }
}
function showSelectedOverview() {
    var selectedOverview = document.getElementById('overviewSelector').value;

    var overviews = document.getElementsByClassName('overview');
    for (var i = 0; i < overviews.length; i++) {
        overviews[i].style.display = 'none';
    }

    var selectedDiv = document.getElementById(selectedOverview);
    if (selectedDiv) {
        selectedDiv.style.display = 'block';
    }
}

document.addEventListener('DOMContentLoaded', function() {
    document.getElementById('overviewSelector').addEventListener('change', showSelectedOverview);
});



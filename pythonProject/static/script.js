document.addEventListener('DOMContentLoaded', function() {
    fetchTopTracks();
    fetchTopArtists();
    fetchUserStats();
    var lastSelectedForm = localStorage.getItem('selectedForm') || 'form1';
    showForm(lastSelectedForm); // Use the last selected form or default to 'form1'
    document.getElementById("formSelector").value = lastSelectedForm; // Update dropdown
    
    var form = document.getElementById('recommendation-form');
    form.onsubmit = function(e) {
        e.preventDefault();
        alert('Form submitted. Replace this alert with actual form handling.');
    };
});
function fetchTopTracks() {
    fetch('/get_page') // Your Flask route for top tracks
        .then(response => response.json())
        .then(tracks => {
            const tracksHtml = tracks.map(track => `<p>${track.name}</p>`).join('');
            document.getElementById('top-tracks').innerHTML = tracksHtml;
        })
        .catch(error => console.error('Error fetching top tracks:', error));
}

function fetchTopArtists() {
    fetch('/user-stats') // Your Flask route that possibly includes artist data
        .then(response => response.json())
        .then(data => {
            const artistsHtml = data.artists.map(artist => `<p>${artist.name}</p>`).join('');
            document.getElementById('trending-artists').innerHTML = artistsHtml;
        })
        .catch(error => console.error('Error fetching top artists:', error));
}

function fetchUserStats() {
    fetch('/user-stats') // Your Flask route for user statistics
        .then(response => response.json())
        .then(stats => {
            // Assuming 'stats' contains the data structured appropriately
            document.getElementById('listening-overview').innerHTML = stats.listeningOverview; // Update as per your data structure
            document.getElementById('top-genres').innerHTML = stats.topGenres; // Example
            document.getElementById('recent-activity').innerHTML = stats.recentActivity; // Example
        })
        .catch(error => console.error('Error fetching user stats:', error));
}

function getUniqueArtists(data) {
    // Extract unique artists from the data
    let artists = data.map(item => item.artist_name);
    return [...new Set(artists)]; // Unique artists
}

function startBillboardRotation() {
    const songs = getMockSongs();
    let currentIndex = 0;

    setInterval(function() {
        if (currentIndex >= songs.length) {
            currentIndex = 0;
        }

        updateBillboard(songs[currentIndex]);
        currentIndex++;
    }, 3000); // Rotate every 3 seconds
}

function updateBillboard(song) {
    const billboard = document.getElementById('billboard');
    billboard.innerHTML = `<div class="billboard-content">${song.track_name} - ${song.artist_name}</div>`;

    const content = billboard.querySelector('.billboard-content');
    content.style.top = '100%';
    setTimeout(() => {
        content.style.top = '0';
    }, 100);

    setTimeout(() => {
        content.style.top = '-100%';
    }, 2900);
}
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
function showOverview() {
    var selectedOverview = document.getElementById("overviewSelector").value;
    localStorage.setItem('selectedOverview', selectedOverview); // Save to localStorage

    // Dynamically find all overview elements
    var overviews = document.querySelectorAll('.overview');

    // Hide all overviews
    overviews.forEach(function(overview) {
        overview.style.display = "none";
    });

    // Show the selected overview
    var overviewToShow = document.getElementById(selectedOverview);
    if (overviewToShow) {
        overviewToShow.style.display = "block";
    }
}

// Initialize the view with the last selected overview or a default
document.addEventListener('DOMContentLoaded', function() {
    var lastSelectedOverview = localStorage.getItem('selectedOverview');
    if (lastSelectedOverview && document.getElementById(lastSelectedOverview)) {
        showOverview(); // Show last selected if it exists
    } else {
        document.getElementById('overviewSelector').value = 'defaultOverviewId'; // Set to default
        showOverview();
    }
});


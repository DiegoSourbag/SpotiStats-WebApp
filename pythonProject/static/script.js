document.addEventListener('DOMContentLoaded', function() {
    fetchTopTracks();
    fetchTopArtists();
    fetchUserStats();
    startBillboardrotation();
});

function fetchTopTracks() {
    fetch('/get-tracks') // Your Flask route for top tracks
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


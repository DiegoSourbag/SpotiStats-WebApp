from api_data_classes import SpotifyAPI
from flask import Flask, render_template
from game import Game
import random as r
from dataset import DataSheet

spodetails = Flask(__name__)
spotifyapi = SpotifyAPI(token_info='token_info', client_id="0a42b7551e884023ba2c5a87046349cd",
        client_secret="a4df7ba3401246e0bb1a5cb991ba38f4",
        redirect_uri="http://localhost:5000/redirect",
        scope = " ".join([
    'ugc-image-upload',
    'user-read-playback-state',
    'user-modify-playback-state',
    'user-read-currently-playing',
    'streaming',
    'app-remote-control',
    'user-read-email',
    'user-read-private',
    'playlist-read-collaborative',
    'playlist-modify-public',
    'playlist-read-private',
    'playlist-modify-private',
    'user-library-modify',
    'user-library-read',
    'user-top-read',
    'user-read-playback-position',
    'user-read-recently-played',
    'user-follow-read',
    'user-follow-modify'
]))
spotifyapi.redirectdef = 'get_tracks'

spodetails.secret_key = "ONcs92894fhno"
spodetails.config['SESSION_COOKIE_NAME'] = 'SpotistatsCookie'

spodetails.add_url_rule(rule='/login', view_func=spotifyapi.login)
spodetails.add_url_rule(rule='/redirect', view_func=spotifyapi.redirectPage)


@spodetails.route('/get-tracks')
def get_tracks():
    sp = spotifyapi.get_info()
    track_info = sp.current_user_top_tracks(limit=50)
    return track_info


@spodetails.route('/user-stats')
def user_stats():
    sp = spotifyapi.get_info()
    track_info = sp.current_user_top_tracks(limit=50, time_range='long_term')
    artist_info = sp.current_user_top_artists(limit=50, time_range='long_term')
    return [track_info, artist_info]


@spodetails.route('/get-recommendations')
def get_recommendations():
    input_artist = '246dkjvS1zLTtiykXe5h60'
    input_tracks = '0RiRZpuVRbi7oqRdSMwhQY'
    artist = input_artist
    tracks = input_tracks
    track = {}
    sp = spotifyapi.get_info()
    track_info = sp.recommendations(limit=10, seed_artists=[artist], seed_tracks=[tracks])
    for i in range(0,10):
        track[i] = [track_info['tracks'][i]['name'], track_info['tracks'][i]['artists'][0]['name']]
    return track


@spodetails.route('/guess-song')
def guess_song():
    songs = []
    sp = spotifyapi.get_info()
    song_info = sp.current_user_top_tracks(limit=50, time_range='long_term')
    for i in range(50):
        song = song_info['items'][i]['name']
        songs.append(song)
    guess = Game(songs).guess_songs()
    return guess


@spodetails.route('/guess-artist')
def guess_artist():
    artists = []
    sp = spotifyapi.get_info()
    artist_info = sp.current_user_top_artists(limit=50, time_range='long_term')
    for i in range(50):
        artist = artist_info['items'][i]['name']
        artists.append(artist)
    guess = Game(artists).guess_artist()
    return guess


@spodetails.route('/guess-playlist')
def guess_playlist():
    guess = {}
    sp = spotifyapi.get_info()
    user_id = sp.me()['display_name']
    user_playlist = sp.user_playlists(user=user_id)
    offset = r.randint(0, len(user_playlist['items']))
    playlist_info = sp.current_user_playlists(limit=10, offset=offset)
    guess_options = Game(playlist_info).guess_playlist()
    random = r.randint(0, len(sp.playlist_tracks(playlist_id=guess_options[0][1])['items'])-1)
    track = sp.playlist_tracks(playlist_id=guess_options[0][1])['items'][random]['track']['name']
    guess['track'] = track
    guess['playlist'] = guess_options[0][0]
    guess['options'] = guess_options[1]
    return guess

@spodetails.route('/')
def home():
    artist_info = DataSheet('files/spotify_artist_data.csv')
    top_artist = artist_info.get_top_list([artist_info.get_columns()[1],
                                           artist_info.get_columns()[2]])

    song_info = DataSheet('files/spotify-2023.csv')
    top_songs = song_info.get_top_list([song_info.get_columns()[0],
                                        song_info.get_columns()[1],
                                        song_info.get_columns()[8]])


    # artist_info.sort(artist_info.get_columns()[9])
    top_followed = artist_info.get_top_list([artist_info.get_columns()[1],
                                            artist_info.get_columns()[8]])
    return {'top_artist': top_artist, 'top_songs': top_songs, 'top_followed': top_followed}


@spodetails.route('/update')
def update_dataset():
    source = DataSheet('files/spotify_artist_data.csv')
    datasheet = source.extract_data()
    sp = spotifyapi.get_info()
    followers_list = []
    popularity_list = []
    for n in range(len(datasheet[source.get_columns()[0]])):
        artist_name = datasheet['Artist Name'][n]
        popularity = sp.search(q='{}'.format(artist_name),
                               type='artist')['artists']['items'][0]['popularity']
        popularity_list.append(str(popularity))
        followers = sp.search(q='{}'.format(artist_name),
                              type='artist')['artists']['items'][0]['followers']['total']
        followers_list.append(str(followers))
    datasheet['follows'] = followers_list
    datasheet['popularity'] = popularity_list
    print(datasheet['popularity'])
    source.update(datasheet)

    return 'updated'

@spodetails.route('/Homepage')
def homepage():
    return render_template('pythonProject/Frontend/Home.html')

@spodetails.route('/loginpage')
def login1():
    return render_template('pythonProject/Frontend/login.html')

if __name__ == "__main__":
    spodetails.run(debug=True)





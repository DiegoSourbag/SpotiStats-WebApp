from api_data_classes import WebApp
from flask import Flask
import spotipy

spotistats = WebApp(token_info='token_info', client_id="0a42b7551e884023ba2c5a87046349cd",
        client_secret="a4df7ba3401246e0bb1a5cb991ba38f4",
        redirect_uri="http://localhost:5000/redirect",
        import_name= __name__,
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

spotistats.secret_key = "ONcs92894fhno"
spotistats.config['SESSION_COOKIE_NAME'] = 'SpotistatsCookie'

spotistats.add_url_rule(rule='/login', view_func=spotistats.login)
spotistats.add_url_rule(rule='/redirect', view_func=spotistats.redirectPage)

@spotistats.route('/get-tracks')
def get_tracks():
    sp = spotistats.get_info()
    track_info = sp.current_user_recently_played(limit=50)
    return track_info

@spotistats.route('/get-top-tracks')
def get_top_tracks():
    sp = spotistats.get_info()
    track_info = sp.current_user_top_tracks(limit=50)
    return track_info

@spotistats.route('/')
def home():
    return 'homescreen'

if __name__ == "__main__":
    spotistats.run(debug=True)


import time
from flask import Flask, request, url_for, redirect, session
import spotipy
from spotipy.oauth2 import SpotifyOAuth


app = Flask(__name__)

app.secret_key = "ONcs92894fhno"
app.config['SESSION_COOKIE_NAME'] = 'DiegosCookie'
TOKEN_INFO = "token_info"


@app.route('/')
def login():
    sp_oauth = create_spotify_ouath()
    auth_url = sp_oauth.get_authorize_url()
    return redirect(auth_url)



@app.route('/redirect')
def redirectPage():
    sp_oauth = create_spotify_ouath()
    session.clear()
    code = request.args.get('code')
    token_info = sp_oauth.get_access_token(code)
    session[TOKEN_INFO] = token_info
    return redirect(url_for('getTracks', _external=True))


@app.route('/getTracks')
def getTracks():
    try:
        # get the token info from the session
        token_info = get_token()
    except:
        # if the token info is not found, redirect the user to the login route
        print('User not logged in')
        return redirect("/")
    sp = spotipy.Spotify(auth=token_info['access_token'])
    return sp.current_user_saved_tracks(limit=10, offset=5, market="ES")

@app.route('/getplaylists')
def getplaylists():
    try:
        # get the token info from the session
        token_info = get_token()
    except:
        # if the token info is not found, redirect the user to the login route
        print('User not logged in')
        return redirect("/")
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
        client_id="0a42b7551e884023ba2c5a87046349cd",
        client_secret="a4df7ba3401246e0bb1a5cb991ba38f4",
        redirect_uri=url_for('redirectPage', _external=True),
        scope='user-library-read playlist-modify-public playlist-modify-private'))
    return sp.current_user_saved_tracks(limit=10, offset=5, market="ES")

def get_token():
    token_info = session.get(TOKEN_INFO, None)
    if not token_info:
        raise Exception('exception')
    now = int(time.time())
    is_expired = token_info['expires_at'] - now < 60
    if (is_expired):
        sp_oauth = create_spotify_ouath()
        token_info = sp_oauth.refresh_access_token(token_info['refresh_token'])
    return token_info


def create_spotify_ouath():
    return SpotifyOAuth(
        client_id="0a42b7551e884023ba2c5a87046349cd",
        client_secret="a4df7ba3401246e0bb1a5cb991ba38f4",
        redirect_uri=url_for('redirectPage', _external=True),
        scope='user-library-read playlist-modify-public playlist-modify-private')
#         scope = " ".join([
#     'ugc-image-upload',
#     'user-read-playback-state',
#     'user-modify-playback-state',
#     'user-read-currently-playing',
#     'streaming',
#     'app-remote-control',
#     'user-read-email',
#     'user-read-private',
#     'playlist-read-collaborative',
#     'playlist-modify-public',
#     'playlist-read-private',
#     'playlist-modify-private',
#     'user-library-modify',
#     'user-library-read',
#     'user-top-read',
#     'user-read-playback-position',
#     'user-read-recently-played',
#     'user-follow-read',
#     'user-follow-modify'
# ]))


if __name__ == "__main__":
    app.run(debug=True)
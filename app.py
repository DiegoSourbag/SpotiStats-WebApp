import time
from flask import Flask, request, url_for, redirect, session
import spotipy
from spotipy.oauth2 import SpotifyOAuth


app = Flask(__name__)

app.secret_key = "ONcs92894fhno"
app.config['SESSION_COOKIE_NAME'] = 'Diegos Cookie'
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
    return sp.current_user_saved_tracks(limit=50, offset=0, market="NL")

@app.route('/getplaylists')
def getplaylists():
    try:
        token_info = get_token()
    except:
        print("user not logged in")
        return redirect('/')
    sp = spotipy.Spotify(auth=token_info['access_token'])
    tracks = sp.user_follow_artists()
    return tracks

def get_token():
    token_info = session.get(TOKEN_INFO, None)
    if not token_info:
        raise "exception"
    now = int(time.time())
    is_expired = token_info['expires_at'] - now < 60
    if (is_expired):
        sp_oauth = create_spotify_ouath()
        token_info = sp_oauth.refresh_access_token(token_info['refresh_token'])
    return token_info


def create_spotify_ouath():
    return SpotifyOAuth(
        client_id="d226512e4faa4d4595a045fada901d06",
        client_secret="d87769cbf01a418a8bef023bcd527e15",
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
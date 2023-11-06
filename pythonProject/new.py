import spotipy
import os
from spotipy.oauth2 import SpotifyClientCredentials

os.environ["SPOTIPY_CLIENT_ID"] = "0a42b7551e884023ba2c5a87046349cd"
os.environ["SPOTIPY_CLIENT_SECRET"] = "a4df7ba3401246e0bb1a5cb991ba38f4"
client_credentials_manager = SpotifyClientCredentials()
sp = spotipy.Spotify(client_credentials_manager=SpotifyClientCredentials())

spotipy.prompt_for_user_token(username='', scope='user-read-currently-playing', client_id='0a42b7551e884023ba2c5a87046349cd', client_secret='a4df7ba3401246e0bb1a5cb991ba38f4', redirect_uri='http://localhost:5000/redirect')

songinfo = sp.current_playback()
print('songinfo')
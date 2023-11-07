import spotipy
from spotipy.oauth2 import SpotifyOAuth

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id="93eda74a66a940438f7b3abc7952dcb2",
                                               client_secret="9195a68f4c8f4dfbb4f7dd1da13ef2b4",
                                               redirect_uri='http://localhost:5000/',
                                               scope="user-read-recently-played"))

results = sp.current_user_recently_played()
print(results)
#401 Unauthorized - The request requires user authentication or, if the request included authorization credentials, authorization has been refused for those credentials.
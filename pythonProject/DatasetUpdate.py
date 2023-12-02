import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dataset import DataSheet
import pandas as pd


def update_dataset():
    source = DataSheet('files/spotify_artist_data.csv')
    datasheet = source.extract_data()
    value_list = []
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id="0a42b7551e884023ba2c5a87046349cd",
                                                   client_secret="a4df7ba3401246e0bb1a5cb991ba38f4",
                                                   redirect_uri="http://localhost:5000/redirect"))

    for n in range(len(datasheet[source.get_columns()[0]])):
        artist_name = datasheet['Artist Name'][n]
        followers = sp.search(q='{}'.format(artist_name),
                            type='artist')['artists']['items'][0]['followers']['total']
        value_list.append(followers)
    return value_list

import time
from flask import request, url_for, redirect, session
import spotipy
from spotipy.oauth2 import SpotifyOAuth, SpotifyClientCredentials


class SpotifyAPI():
    redirectdef = None
    def __init__(self, token_info, client_id, client_secret, redirect_uri, scope):
        self.token_info = token_info
        self.client_id = client_id
        self.client_secret = client_secret
        self.client_redirect_uri = redirect_uri
        self.scope = scope

    def get_token(self):
        token_info = session.get(self.token_info, None)
        if not token_info:
            raise Exception('exception')
        now = int(time.time())
        is_expired = token_info['expires_at'] - now < 60
        if is_expired:
            sp_oauth = self.create_spotify_oath()
            token_info = sp_oauth.refresh_access_token(token_info['refresh_token'])
        return token_info


    def create_spotify_oath(self):
        return SpotifyOAuth(
            client_id=self.client_id,
            client_secret=self.client_secret,
            redirect_uri=self.client_redirect_uri,
            scope=self.scope)

    def login(self):
        sp_oauth = self.create_spotify_oath()
        auth_url = sp_oauth.get_authorize_url()
        return redirect(auth_url)


    def redirectPage(self):
        sp_oauth = self.create_spotify_oath()
        session.clear()
        code = request.args.get('code')
        token_info = sp_oauth.get_access_token(code)
        session[self.token_info] = token_info
        return redirect(url_for(self.redirectdef, _external=True))

    def get_user_info(self):
        try:
            # get the token info from the session
            token_info = self.get_token()
        except:
            # if the token info is not found, redirect the user to the login route
            print('User not logged in')
            return redirect("/")
        sp = spotipy.Spotify(auth=token_info['access_token'])
        return sp

    def get_info(self):
        client_credentials_manager = SpotifyClientCredentials(client_id=self.client_id,
                                                              client_secret=self.client_secret)
        sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)
        return sp





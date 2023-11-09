import time
from flask import Flask, request, url_for, redirect, session
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from werkzeug import Response as BaseResponse


class WebApp(Flask):
    def __init__(self, token_info, client_id, client_secret, redirect_uri, scope, import_name: str):
        super().__init__(import_name)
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
        if (is_expired):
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


    def redirectPage(self, redirectlink):
        sp_oauth = self.create_spotify_oath()
        session.clear()
        code = request.args.get('code')
        token_info = sp_oauth.get_access_token(code)
        session[self.token_info] = token_info
        return redirect(url_for(redirectlink, _external=True))

    def get_info(self, api_query):
        query = api_query
        try:
            # get the token info from the session
            token_info = self.get_token()
        except:
            # if the token info is not found, redirect the user to the login route
            print('User not logged in')
            return redirect("/")
        sp = spotipy.Spotify(auth=token_info['access_token'])
        return sp.current_user_saved_tracks(limit=50, offset=0, market="NL")






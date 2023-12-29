import time
from flask import request, url_for, redirect, session
import spotipy
from spotipy.oauth2 import SpotifyOAuth, SpotifyClientCredentials


class SpotifyAPI():
    '''
    A class which interact with the Spotify's Web API using OAuth authentication.

    :parameter:
        token_info (str): session key for the token information
        client_id (str): Spotify client ID
        client_secret (str): Spotify client secret
        redirect_uri (str): Redirect URI for OAuth
        scope (str): Spotify Scope of access
    '''
    redirectdef = None

    def __init__(self, token_info, client_id, client_secret, redirect_uri, scope):
        '''
        Initializes the SpotifyAPI with the required credentials and information.

        :param str:
            token_info (str): session key for the token information
            client_id (str): Spotify client ID
            client_secret (str): Spotify client secret
            redirect_uri (str): Redirect URI for OAuth
            scope (str): Scope of access
        '''

        self.token_info = token_info
        self.client_id = client_id
        self.client_secret = client_secret
        self.client_redirect_uri = redirect_uri
        self.scope = scope

    def get_token(self):
        '''
        Retrieves the current token information from the session or refreshes the token if it's expired.

        :return:
            dict: The current token information
        :raises Exception:
            If token information is not available in the session
        '''
        token_info = session.get(self.token_info, None)
        if not token_info:
            raise Exception()
        now = int(time.time())
        if_expired = token_info['expires_at'] - now < 60
        if if_expired:
            sp_oauth = self.create_spotify_oath()
            token_info = sp_oauth.refresh_access_token(token_info['refresh_token'])
        return token_info

    def delete_token(self):
        '''
        Removes token information from the session and logs out the user from Spotify.

        :return:
            Flask redirect to Spotify logout page
        '''
        [session.pop(key) for key in list(session.keys())]
        return redirect('http://accounts.spotify.com/logout')

    def create_spotify_oath(self):
        '''
        Makes a SpotifyOAuth object for handling OAuth authentication.

        :return:
            SpotifyOAuth: The SpotifyOAuth object
        '''
        return SpotifyOAuth(
            client_id=self.client_id,
            client_secret=self.client_secret,
            redirect_uri=self.client_redirect_uri,
            scope=self.scope)

    def login(self):
        '''
        Starts the login process using the Spotify OAuth.

        :return:
            Flask redirect response object to the Spotify authorization URL
        '''
        sp_oauth = self.create_spotify_oath()
        auth_url = sp_oauth.get_authorize_url()
        return redirect(auth_url)


    def redirectPage(self):
        '''
        Handles the redirect from Spotify's authorization page, retrieves access tokens,
        and stores them in the session.

        :return:
            Flask redirect to the redirect page of the class
        '''
        sp_oauth = self.create_spotify_oath()
        session.clear()
        code = request.args.get('code')
        token_info = sp_oauth.get_access_token(code, check_cache=False)
        session[self.token_info] = token_info
        return redirect(url_for(self.redirectdef, _external=True))

    def get_spotify_info(self):
        '''
        Creates a Spotify client for accessing the Spotify Web API for non-user orientated information.

        :return:
            spotipy.Spotify: The Spotify client object to create url-requests for the API
        '''
        client_credentials_manager = SpotifyClientCredentials(client_id=self.client_id,
                                                              client_secret=self.client_secret)
        sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)
        return sp

    def get_user_info(self):
        '''
        Retrieves user-specific information about the current authenticated Spotify user.

        :return:
            spotipy.Spotify or Flask redirect: The Spotify client object to create url-requests
            for the API for user-specific data or redirect to the homepage if not authenticated
        '''
        try:
            token_info = self.get_token()
        except:
            return redirect("/")
        sp = spotipy.Spotify(auth=token_info['access_token'])
        return sp





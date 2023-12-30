import unittest
from unittest.mock import patch, MagicMock
from spotify_api import SpotifyAPI
from flask import Flask


class TestSpotifyAPI(unittest.TestCase):

    def setUp(self):
        self.app = Flask(__name__)
        self.token_info_key = 'token_info'
        self.client_id = 'client_id'
        self.client_secret = 'client_secret'
        self.redirect_uri = 'http://redirect_uri'
        self.scope = 'user-read-private'
        self.spotify_api = SpotifyAPI(self.token_info_key, self.client_id,
                                      self.client_secret, self.redirect_uri, self.scope)

    @patch('spotify_api.session')
    def test_get_token_no_token(self, mock_session):
        with self.app.test_request_context('/'):
            mock_session.get.return_value = None
            with self.assertRaises(Exception):
                self.spotify_api.get_token()

    @patch('spotify_api.session')
    @patch('spotify_api.SpotifyOAuth')
    def test_get_token_expired(self, mock_spotify_oauth, mock_session):
        with self.app.test_request_context('/'):
            mock_session.get.return_value = {'expires_at': 0, 'refresh_token': 'refresh_token'}
            mock_spotify_oauth.return_value.refresh_access_token.return_value = 'new_token_info'
            token = self.spotify_api.get_token()
            self.assertEqual(token, 'new_token_info')

    @patch('spotify_api.session')
    def test_delete_token(self, mock_session):
        with self.app.test_request_context('/'):
            mock_session.keys.return_value = ['key1', 'key2']
            response = self.spotify_api.delete_token()
            self.assertEqual(response.status_code, 302)
            self.assertEqual(response.location, 'http://accounts.spotify.com/logout')
            mock_session.pop.assert_called()

    @patch('spotify_api.SpotifyOAuth')
    def test_login(self, mock_spotify_oauth):
        with self.app.test_request_context('/'):
            mock_spotify_oauth.return_value.get_authorize_url.return_value = 'http://auth_url'
            response = self.spotify_api.login()
            self.assertEqual(response.status_code, 302)
            self.assertEqual(response.location, 'http://auth_url')

    @patch('spotify_api.SpotifyOAuth')
    @patch('spotify_api.session')
    @patch('spotify_api.request')
    def test_redirect_page(self, mock_request, mock_session, mock_spotify_oauth):
        with self.app.test_request_context('/'):
            mock_request.args.get.return_value = 'code'
            mock_spotify_oauth.return_value.get_access_token.return_value = 'token_info'
            self.spotify_api.redirectdef = 'redirect_def'
            response = self.spotify_api.redirectPage()
            self.assertEqual(response.status_code, 302)
            mock_session.__setitem__.assert_called_with(self.token_info_key, 'token_info')

    @patch('spotify_api.SpotifyClientCredentials')
    def test_get_info(self, mock_spotify_client_credentials):
        with self.app.test_request_context('/'):
            sp = self.spotify_api.get_spotify_info()
            mock_spotify_client_credentials.assert_called_with(client_id=self.client_id,
                                                               client_secret=self.client_secret)


if __name__ == '__main__':
    unittest.main()

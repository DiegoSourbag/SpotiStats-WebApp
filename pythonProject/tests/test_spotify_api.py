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

    @patch('spotify_api.SpotifyOAuth')
    def test_login(self, mock_spotify_oauth):
        with self.app.test_request_context('/'):
            mock_spotify_oauth.return_value.get_authorize_url.return_value = 'http://auth_url'
            response = self.spotify_api.login()
            self.assertEqual(response.status_code, 302)
            self.assertEqual(response.location, 'http://auth_url')

    @patch('spotify_api.SpotifyClientCredentials')
    def test_get_info(self, mock_spotify_client_credentials):
        with self.app.test_request_context('/'):
            sp = self.spotify_api.get_spotify_info()
            mock_spotify_client_credentials.assert_called_with(client_id=self.client_id,
                                                               client_secret=self.client_secret)


if __name__ == '__main__':
    unittest.main()

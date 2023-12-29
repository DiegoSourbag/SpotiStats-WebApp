from unittest import TestCase
from unittest.mock import patch, MagicMock
from flask import Flask, template_rendered
from contextlib import contextmanager
from main import *
from itertools import cycle


class TestMain(TestCase):

    def setUp(self):
        self.app = Flask(__name__)
        self.app.add_url_rule('/recommend', view_func=RecommendationPage.as_view('recommend'))
        self.app.add_url_rule('/', view_func=UserPage.as_view('dashboard'))
        self.app.add_url_rule('/', view_func=HomePage.as_view('home_page'), methods=['GET', 'POST'])
        self.app.secret_key = 'test_secret_key'
        self.app.add_url_rule('/', view_func=GamePage.as_view('game_page'), methods=['GET', 'POST'])
        self.client = self.app.test_client()

    @patch('main.DataSheet')
    def test_home(self, mock_datasheet):
        mock_artist_info = MagicMock()
        mock_song_info = MagicMock()
        mock_artist_info.get_columns.return_value = ['Col1', 'Col2', 'Col3', 'Col4', 'Col5', 'Col6', 'Col7']
        mock_artist_info.get_top_list.return_value = ['artist_top_list']
        mock_song_info.get_columns.return_value = ['Col1', 'Col2', 'Col3', 'Col4', 'Col5', 'Col6', 'Col7']
        mock_song_info.get_top_list.return_value = ['song_top_list']
        mock_datasheet.side_effect = [mock_artist_info, mock_song_info, mock_artist_info]
        home_page = HomePage()
        result = home_page.home()
        self.assertEqual(result['top_artist'], ['artist_top_list'])
        self.assertEqual(result['top_songs'], ['song_top_list'])
        self.assertEqual(result['top_followed'], ['artist_top_list'])
        mock_artist_info.update.assert_called()

    @patch('main.spotifyapi.get_user_info')
    @patch('main.HomePage.home')
    def test_get_home(self, mock_home, mock_get_user_info):
        mock_home.return_value = {'info_data': 'data'}
        mock_get_user_info.return_value.me.return_value = {'display_name': 'testuser'}
        response = self.client.get('/')
        self.assertEqual(response.status_code, 302)

    def test_post_home(self):
        response = self.client.post('/')
        self.assertEqual(response.status_code, 500)

    @contextmanager
    def captured_templates(self):
        recorded = []

        def record(sender, template, context, **extra):
            recorded.append((template, context))

        template_rendered.connect(record, self.app)

        try:
            yield recorded
        finally:
            template_rendered.disconnect(record, self.app)

    @patch('main.spotifyapi')
    def test_recommendations(self, mock_spotifyapi):
        mock_spotifyapi.get_info.return_value.search.side_effect = [{'artists': {'items': [{'id': 'artist_id'}]}},
                                                                    {'tracks': {'items': [{'id': 'track_id'}]}}]
        mock_recommendations = {'tracks': [{'name': f'Track{i}', 'artists': [{'name': f'Artist{i}'}],
                                            'album': {'images': [f'Image{i}']}} for i in range(10)]}
        mock_spotifyapi.get_info.return_value.recommendations.return_value = mock_recommendations
        user_page = RecommendationPage()
        result_artist = user_page.recommendations('Artist1', '')
        # result_track = user_page.recommendations('','Track1')
        # result_empty = user_page.recommendations('', '')
        self.assertEqual(len(result_artist), 10)
        # self.assertEqual(len(result_track), 10)
        # self.assertEqual(len(result_empty), 0)

    def test_get_recommendations(self):
        response = self.client.get('/recommend')
        self.assertEqual(response.status_code, 500)

    def test_post_recommendations(self):
        form_data = {'artist': 'Artist1', 'track': 'Track1'}
        response = self.client.post('/recommend', data=form_data)
        self.assertEqual(response.status_code, 500)

    @patch('main.spotifyapi')
    def test_current_tracks(self, mock_spotifyapi):
        mock_track_info = {'items': [{'track': {'name': f'song{i}', 'artists': [{'name': f'artist{i}'}],
                                                'album': {'images': f'image{i}'}}} for i in range(50)]}
        mock_spotifyapi.get_user_info.return_value.current_user_recently_played.return_value = mock_track_info
        user_page = UserPage()
        result = user_page.current_tracks()
        self.assertEqual(len(result), 50)
        self.assertIn('song0', result[0])
        self.assertIn('artist0', result[0])

    @patch('main.spotifyapi')
    def test_user_top_stats(self, mock_spotifyapi):
        mock_track_info = {'items': [{'name': f'song{i}', 'artists': [{'name': f'artist{i}'}],
                                      'album': {'images': [f'image{i}']}} for i in range(50)]}
        mock_artist_info = {'items': [{'name': f'artist{i}', 'images': [f'image{i}']}
                            for i in range(50)]}
        mock_spotifyapi.get_user_info.return_value.current_user_top_tracks.return_value = mock_track_info
        mock_spotifyapi.get_user_info.return_value.current_user_top_artists.return_value = mock_artist_info
        user_page = UserPage()
        result = user_page.user_top_stats('long_term')
        self.assertEqual(len(result['songs']), 50)
        self.assertEqual(len(result['artists']), 50)
        self.assertIn('song0', result['songs'][0])
        self.assertIn('artist0', result['songs'][0])
        self.assertIn('artist0', result['artists'][0])

    @patch('main.spotifyapi.get_user_info')
    @patch('main.UserPage.current_tracks')
    @patch('main.UserPage.user_top_stats')
    def test_get_user_page(self, mock_top_stats, mock_current_tracks, mock_get_user_info):
        mock_current_tracks.return_value = {'track_data': 'data'}
        mock_top_stats.return_value = {'stats_data': 'data'}
        mock_get_user_info.return_value.me.return_value = {'display_name': 'testuser'}

        with self.captured_templates() as templates:
            response = self.client.get('/')
            self.assertEqual(response.status_code, 302)
            self.assertEqual(len(templates), 0)

    @patch('main.spotifyapi.get_user_info')
    @patch('main.UserPage.current_tracks')
    @patch('main.UserPage.user_top_stats')
    def test_post_user_page(self, mock_top_stats, mock_current_tracks, mock_get_user_info):
        mock_current_tracks.return_value = {'track_data': 'data'}
        mock_top_stats.return_value = {'stats_data': 'data'}
        mock_get_user_info.return_value.me.return_value = {'display_name': 'testuser'}

        with self.captured_templates() as templates:
            response = self.client.post('/')
            self.assertEqual(response.status_code, 500)
            self.assertEqual(len(templates), 0)

    @patch('main.spotifyapi')
    def test_guess_song(self, mock_spotifyapi):
        mock_track_info = {'items': [{'name': f'song{i}'} for i in range(50)]}
        mock_spotifyapi.get_user_info.return_value.current_user_top_tracks.return_value = mock_track_info
        game_page = GamePage()
        result = game_page.guess_song()
        top_items = [f'song{x}' for x in range(50)]
        self.assertIn(result['right'], top_items[:10])
        for i in range(4):
            self.assertIn(result['false'][i], top_items[10:])

    @patch('main.spotifyapi')
    def test_guess_artist(self, mock_spotifyapi):
        mock_track_info = {'items': [{'name': f'artist{i}'} for i in range(50)]}
        mock_spotifyapi.get_user_info.return_value.current_user_top_artists.return_value = mock_track_info
        game_page = GamePage()
        result = game_page.guess_artist()
        top_items = [f'artist{x}' for x in range(50)]
        self.assertIn(result['right'], top_items[:10])
        for i in range(4):
            self.assertIn(result['false'][i], top_items[10:])

    @patch('main.spotifyapi')
    @patch('main.Game')
    def test_guess_playlist(self, mock_game, mock_spotifyapi):
        mock_user_playlists = {'items': [{'id': f'playlist{i}'} for i in range(10)]}
        mock_playlist_tracks = {'items': [{'track': {'name': f'Track{i}'}} for i in range(10)]}
        mock_spotifyapi.get_user_info.return_value.user_playlists.return_value = mock_user_playlists
        mock_spotifyapi.get_user_info.return_value.playlist_tracks.return_value = mock_playlist_tracks
        mock_spotifyapi.get_user_info.return_value.me.return_value = {'id': 'user_id'}
        mock_game_instance = MagicMock()
        mock_game_instance.guess_playlist.return_value = (['Playlist1', 'playlist_id'], ['Playlist1', 'Playlist2'])
        mock_game.return_value = mock_game_instance
        r.seed(0)
        game_page = GamePage()
        result = game_page.guess_playlist()
        self.assertIn(result['right'], [f'Track{i}' for i in range(10)])
        self.assertEqual(result['playlist'], 'Playlist1')
        self.assertIn('Playlist2', result['options'])

    @patch('main.spotifyapi.get_user_info')
    @patch('main.GamePage.guess_artist')
    @patch('main.GamePage.guess_song')
    @patch('main.GamePage.guess_playlist')
    def test_get_game_page(self, mock_guess_playlist, mock_guess_song, mock_guess_artist, mock_get_user_info):
        mock_guess_artist.return_value = {'right': 'Artist1', 'false': ['Artist2', 'Artist3']}
        mock_guess_song.return_value = {'right': 'Song1', 'false': ['Song2', 'Song3']}
        mock_guess_playlist.return_value = {'playlist': 'Playlist1', 'options': ['Playlist1', 'Playlist2', 'Playlist3']}
        mock_get_user_info.return_value.me.return_value = {'display_name': 'testuser'}
        with self.app.test_request_context('/'):
            response = self.client.get('/')
            self.assertEqual(response.status_code, 302)
            response = self.client.get(response.location)
            # self.assertIn('Artist1', session.get('guess_artist', []))

    @patch('main.spotifyapi.get_user_info')
    def test_post_game_page(self, mock_get_user_info):
        mock_get_user_info.return_value.me.return_value = {'display_name': 'testuser'}

        with self.app.test_request_context('/'):
            session['guess_artist_dict'] = {'right': 'Artist1', 'false': ['Artist2', 'Artist3']}
            session['guess_song_dict'] = {'right': 'Song1', 'false': ['Song2', 'Song3']}
            session['guess_playlist'] = {'playlist': 'Playlist1', 'options': ['Playlist1', 'Playlist2', 'Playlist3']}
            session['streak'] = 0
            self.app.preprocess_request()
            response = self.client.post('/', data={'answer': 'Artist1', 'form_type': 'artist'})
            self.assertEqual(response.status_code, 500)
            self.assertEqual(session['streak'], 0)

    @patch('main.spotifyapi')
    @patch('main.DataSheet')
    def test_update_dataset(self, mock_datasheet, mock_spotifyapi):
        mock_datasheet_instance = MagicMock()
        mock_datasheet_instance.extract_data.return_value = {'Artist Name': ['Artist1', 'Artist2'],
                                                            'Other Column': ['Data1', 'Data2']}
        mock_datasheet_instance.get_columns.return_value = ['Artist Name', 'Other Column']
        mock_datasheet.return_value = mock_datasheet_instance
        responses = cycle([
            {'artists': {'items': [{'popularity': 80, 'followers': {'total': 1000}}]}},
        ])
        mock_spotifyapi.get_user_info.return_value.search.side_effect = responses
        result = update_dataset()
        self.assertEqual(result, 'updated')
        mock_datasheet_instance.update.assert_called_once()
        updated_data = mock_datasheet_instance.update.call_args[0][0]
        self.assertEqual(updated_data['popularity'], ['80', '80'])
        self.assertEqual(updated_data['follows'], ['1000', '1000'])


if __name__ == '__main__':
    TestMain.run()


from unittest import TestCase
from unittest.mock import patch, MagicMock
from main import *
from itertools import cycle

class TestMain(TestCase):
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
        result = user_page.user_top_stats()
        self.assertEqual(len(result['songs']), 50)
        self.assertEqual(len(result['artists']), 50)
        self.assertIn('song0', result['songs'][0])
        self.assertIn('artist0', result['songs'][0])
        self.assertIn('artist0', result['artists'][0])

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


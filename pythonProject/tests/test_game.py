from unittest import TestCase
import random as r
from game import Game


class TestGame(TestCase):
    def test_guess_items(self):
        top_items = [x for x in range(50)]
        self.assertIn(Game(top_items).guess_item()['right'], top_items[:10])
        for item in Game(top_items).guess_item()['false']:
            self.assertIn(item, top_items[10:])

    def test_guess_playlist(self):
        playlists = {'items': [{'name': i, 'id': i} for i in range(10)]}
        r.seed(0)
        game = Game(playlists)
        chosen_playlist, options = game.guess_playlist()
        self.assertIn(chosen_playlist[0], options)
        expected_options = [i for i in range(10)]
        self.assertEqual(sorted(options), sorted(expected_options))
        self.assertIsInstance(chosen_playlist, list)
        self.assertEqual(len(chosen_playlist), 2)


if __name__ == '__main__':
    TestGame.run()


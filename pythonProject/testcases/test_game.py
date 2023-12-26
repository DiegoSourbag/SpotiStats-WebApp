from unittest import TestCase
from game import Game

class TestGame(TestCase):
    def test_guess_items(self):
        top_items = [x for x in range(50)]
        self.assertIn(Game(top_items).guess_item()['right'], top_items[:10])
        for item in Game(top_items).guess_item()['false']:
            self.assertIn(item, top_items[10:])

if __name__ == '__main__':
    TestGame.run()


import unittest
from recommendation_form import RecommendForm


class TestRecommendForm(unittest.TestCase):

    def test_form_fields(self):
        form = RecommendForm()
        self.assertTrue(hasattr(form, 'artist'))
        self.assertTrue(hasattr(form, 'track'))
        self.assertTrue(hasattr(form, 'button'))
        self.assertEqual(form.artist.label.text, 'Artist you like: ')
        self.assertEqual(form.track.label.text, 'Song you like (optional): ')
        self.assertEqual(form.artist.data, "")
        self.assertEqual(form.track.data, "")

    def test_form_submission(self):
        form_data = {'artist': 'Nirvana', 'track': 'Smells Like Teen Spirit'}
        form = RecommendForm(data=form_data)
        self.assertEqual(form.artist.data, 'Nirvana')
        self.assertEqual(form.track.data, 'Smells Like Teen Spirit')


if __name__ == '__main__':
    unittest.main()

import unittest
from story_generator import get_random_story, TEMPLATES, names, places, actions, objects, resolutions

class TestStoryGenerator(unittest.TestCase):

    def test_random_story_generation(self):
        # Test random story without specifying genre
        story, genre = get_random_story()
        self.assertIn(genre, TEMPLATES.keys())
        self.assertTrue(len(story) > 0)

    def test_genre_specific_story_generation(self):
        # Test story generation for each genre
        for genre in TEMPLATES.keys():
            story, returned_genre = get_random_story(genre)
            self.assertEqual(genre, returned_genre)
            self.assertTrue(len(story) > 0)
            
    def test_words_exist_in_lists(self):
        # Ensure our default word lists have elements
        self.assertTrue(len(names) > 0)
        self.assertTrue(len(places) > 0)
        self.assertTrue(len(actions) > 0)
        self.assertTrue(len(objects) > 0)
        self.assertTrue(len(resolutions) > 0)

if __name__ == '__main__':
    unittest.main()
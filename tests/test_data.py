import json
import tempfile
import unittest
from pathlib import Path

from match.data import load_profiles, load_tags


class DataTest(unittest.TestCase):
    def test_tags_are_not_repeated(self):
        tags = load_tags()
        self.assertEqual(len(tags), len(set(tags)))

    def test_sample_profiles_only_use_known_tags(self):
        self.assertTrue(load_profiles())

    def test_an_unknown_tag_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "profiles.json"
            path.write_text(json.dumps([{"name": "X", "tags": ["nao-existe"]}]))
            with self.assertRaises(ValueError):
                load_profiles(path)


if __name__ == "__main__":
    unittest.main()

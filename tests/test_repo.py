import json
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Repo(unittest.TestCase):
    def test_root_layout(self):
        root = sorted(d for d in os.listdir(ROOT) if not d.startswith(".git"))
        self.assertEqual(root, [".claude-plugin", "LICENSE", "README.md", "game", "tests"])

    def test_no_skill_folders_left(self):
        for d in os.listdir(ROOT):
            self.assertFalse(os.path.isfile(os.path.join(ROOT, d, "SKILL.md")), d)

    def test_manifests_are_consistent(self):
        with open(os.path.join(ROOT, ".claude-plugin", "plugin.json")) as fh:
            plugin = json.load(fh)
        with open(os.path.join(ROOT, ".claude-plugin", "marketplace.json")) as fh:
            market = json.load(fh)
        self.assertEqual(plugin["name"], "day-trader-skill")
        self.assertNotIn("skills", plugin)
        self.assertEqual(market["plugins"][0]["name"], plugin["name"])

    def test_game_exists(self):
        self.assertTrue(os.path.isfile(os.path.join(ROOT, "game", "index.html")))


if __name__ == "__main__":
    unittest.main()

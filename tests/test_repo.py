import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Repo(unittest.TestCase):
    def test_root_layout(self):
        root = sorted(d for d in os.listdir(ROOT) if not d.startswith(".git"))
        self.assertEqual(root, [".claude-plugin", "LICENSE", "README.md", "tests"])


if __name__ == "__main__":
    unittest.main()

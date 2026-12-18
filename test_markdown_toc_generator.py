import unittest
from markdown_toc_generator import generate_toc
class T(unittest.TestCase):
    def test_toc(self):
        md = "# Title\n## Getting Started!\n```\n## Not Real\n```\n### Install Steps\n"
        out = generate_toc(md)
        self.assertIn("- [Getting Started!](#getting-started)", out)
        self.assertIn("  - [Install Steps](#install-steps)", out)
        self.assertNotIn("Not Real", out)
if __name__ == "__main__": unittest.main()

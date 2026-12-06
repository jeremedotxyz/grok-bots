"""Tests for the grok-bots guide repo. No api credits needed — nothing here calls x.ai."""
import ast
import os
import py_compile
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src", "grok_bots")


class TestRecipes(unittest.TestCase):
    def test_all_recipe_files_compile(self):
        for name in sorted(os.listdir(SRC)):
            if name.endswith(".py"):
                py_compile.compile(os.path.join(SRC, name), doraise=True)

    def test_recipe_entry_points_exist(self):
        expected = {
            "factcheck.py": ["factcheck"],
            "weatherbot.py": ["get_weather", "ask"],
            "seebot.py": ["describe_image"],
            "chatty.py": ["chat"],
        }
        for fname, names in expected.items():
            with open(os.path.join(SRC, fname)) as f:
                tree = ast.parse(f.read())
            defined = {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
            for name in names:
                self.assertIn(name, defined, f"{fname} should define {name}")

    def test_picbot_targets_the_images_endpoint(self):
        # picbot runs a request at import time, so check it by reading, never importing.
        with open(os.path.join(SRC, "picbot.py")) as f:
            src = f.read()
        self.assertIn("/v1/images/generations", src)
        self.assertIn("grok-imagine-image", src)

    def test_recipe_modules_import_with_a_dummy_key(self):
        # module-level client construction needs *some* key string, not a real one.
        os.environ["XAI_API_KEY"] = "test-dummy-key"
        from grok_bots import factcheck, weatherbot, seebot, chatty
        self.assertTrue(callable(factcheck.factcheck))
        self.assertTrue(callable(weatherbot.ask))
        self.assertTrue(callable(seebot.describe_image))
        self.assertTrue(callable(chatty.chat))


class TestGuideIntegrity(unittest.TestCase):
    def test_readme_docs_table_links_all_exist(self):
        readme = open(os.path.join(ROOT, "README.md")).read()
        for target in sorted(set(re.findall(r"\((docs/[a-z0-9-]+\.md)\)", readme))):
            self.assertTrue(
                os.path.exists(os.path.join(ROOT, target)),
                f"README links to {target}, which does not exist",
            )

    def test_changelog_and_citation_match_version(self):
        changelog = open(os.path.join(ROOT, "CHANGELOG.md")).read()
        self.assertIn("## 0.1.0", changelog)
        citation = open(os.path.join(ROOT, "CITATION.cff")).read()
        self.assertIn("version: 0.1.0", citation)
        self.assertIn("date-released: 2026-12-06", citation)

    def test_social_preview_assets_exist(self):
        self.assertTrue(os.path.exists(os.path.join(ROOT, "docs", "assets", "social-preview.png")))
        self.assertTrue(os.path.exists(os.path.join(ROOT, "docs", "assets", "social-preview.svg")))


if __name__ == "__main__":
    unittest.main()

import tempfile
import unittest
from pathlib import Path

from install import LANGS, ROOT, TARGETS, install


class InstallationTests(unittest.TestCase):
    def test_matrix(self):
        for app, folder in TARGETS.items():
            for lang in LANGS:
                with self.subTest(app=app, lang=lang), tempfile.TemporaryDirectory() as tmp:
                    home = Path(tmp)
                    dest = install(app, lang, home)
                    self.assertEqual(dest, home / folder / "skills" / "du-contra")
                    content = (dest / "SKILL.md").read_bytes()
                    source = ROOT / "skills" / lang / "du-contra" / "SKILL.md"
                    self.assertEqual(content, source.read_bytes())
                    self.assertTrue(content.decode().startswith("---\nname: du-contra\n"))
                    with self.assertRaises(FileExistsError):
                        install(app, "es" if lang == "en" else "en", home)
                    self.assertEqual(content, (dest / "SKILL.md").read_bytes())

    def test_docs(self):
        import re
        for path in ROOT.glob("README*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if not link.startswith(("https://", "#")):
                    self.assertTrue((ROOT / link).is_file(), link)

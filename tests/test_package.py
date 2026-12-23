import unittest
from zipfile import ZipFile
from install import LANGS, ROOT


class DistributionTests(unittest.TestCase):
    def test_artifacts_match_sources(self):
        for lang in LANGS:
            source = ROOT / "skills" / lang / "du-contra" / "SKILL.md"
            text = source.read_text(encoding="utf-8")
            output = ROOT / "downloads" / f"du-contra-{lang}"
            with ZipFile(output.with_suffix(".zip")) as archive:
                self.assertEqual(archive.namelist(), ["du-contra/SKILL.md"])
                self.assertEqual(archive.read("du-contra/SKILL.md").decode(), text)
            portable = output.with_suffix(".md").read_text(encoding="utf-8")
            self.assertEqual(portable, text.split("---\n", 2)[2].lstrip())

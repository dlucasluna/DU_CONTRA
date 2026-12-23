import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace

import du_contra as du
from agent_profiles import filename, profile


class AgentTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.project = self.root / "example"
        self.project.mkdir()
        (self.project / "a.txt").write_text("first")

    def test_native_installers(self):
        for lang in du.LANGS:
            for app in du.TARGETS:
                with self.subTest(lang=lang, app=app):
                    home = self.root / lang
                    path = du.install_profile(app, lang, home)
                    self.assertEqual(path, home / ("." + app) / "agents" / filename(app))
                    data = path.read_text(encoding="utf-8")
                    self.assertEqual(data, profile(app, lang))
                    with self.assertRaises(FileExistsError):
                        du.install_profile(app, lang, home)
                    if app == "codex":
                        import tomllib
                        self.assertEqual(tomllib.loads(data)["sandbox_mode"], "read-only")

    def test_history(self):
        folder = du.history_dir(self.project, self.root)
        du.save(folder, "pending")
        self.assertEqual(du.previous(folder), "pending")
        self.assertEqual(du.previous(du.history_dir(self.root, self.root)), "")

    def test_scope(self):
        for name in [".env", "../outside", "secret.key", "binary"]:
            (self.project / name).write_bytes(b"\0" if name == "binary" else b"data")
            with self.assertRaises(ValueError):
                du.sources(self.project, [name])

    def test_monitor_ignores_unchanged_files(self):
        args = SimpleNamespace(project=self.project, include=["a.txt"], watch=10,
                               no_memory=True, lang="en", mode="fiscal", task="review", fix=False)
        def change():
            yield
            (self.project / "a.txt").write_text("second")
            yield
            raise KeyboardInterrupt
        waits = change()
        with patch.object(du, "invoke", return_value="result") as call, \
                patch.object(du.time, "sleep", side_effect=lambda _: next(waits)), \
                patch("builtins.print"), patch.object(du, "save") as save:
            with self.assertRaises(KeyboardInterrupt):
                du.review(args)
            self.assertEqual(call.call_count, 2)
            self.assertIn("second", call.call_args.args[1])
            save.assert_not_called()

    def test_permissions(self):
        for fix in [True, False]:
            with patch.object(du.shutil, "which", return_value="codex"), \
                    patch.object(du.subprocess, "run") as run:
                def fake(cmd, **kwargs):
                    Path(cmd[-2]).write_text("report")
                run.side_effect = fake
                du.invoke(self.project, "review", fix)
                cmd = run.call_args.args[0]
                self.assertEqual(cmd[cmd.index("--sandbox")+1], "workspace-write" if fix else "read-only")

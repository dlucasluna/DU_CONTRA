"""Build reproducible ZIPs for upload and plain Markdown for chat clients."""
from zipfile import ZipFile, ZipInfo
from install import LANGS, ROOT


def build():
    output = ROOT / "downloads"
    output.mkdir(exist_ok=True)
    for lang in LANGS:
        text = (ROOT / "skills" / lang / "du-contra" / "SKILL.md").read_text(encoding="utf-8")
        data = text.encode("utf-8")
        with ZipFile(output / f"du-contra-{lang}.zip", "w") as archive:
            item = ZipInfo("du-contra/SKILL.md")
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            archive.writestr(item, data)
        body = text.split("---\n", 2)[2].lstrip()
        (output / f"du-contra-{lang}.md").write_bytes(body.encode("utf-8"))


if __name__ == "__main__":
    build()

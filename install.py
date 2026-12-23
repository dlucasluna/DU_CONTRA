"""Install one local DU_CONTRA skill. Python 3.9+, standard library only."""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TARGETS = {"codex": ".agents", "claude": ".claude", "gemini": ".gemini"}
LANGS = ("pt-BR", "en", "es")


def install(app, lang, home):
    source = ROOT / "skills" / lang / "du-contra" / "SKILL.md"
    content = source.read_bytes()
    target = home / TARGETS[app] / "skills" / "du-contra"
    target.mkdir(parents=True, exist_ok=False)
    with (target / "SKILL.md").open("xb") as stream:
        stream.write(content)
    return target


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("app", choices=TARGETS)
    parser.add_argument("lang", choices=LANGS)
    args = parser.parse_args()
    try:
        print(install(args.app, args.lang, Path.home()))
    except FileExistsError as error:
        parser.exit(1, f"Existing folder / Pasta existente / Carpeta existente: {error.filename}\n")

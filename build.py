"""Build the static GitHub Pages site."""

import json
from pathlib import Path
from shutil import copyfile

import excuse

ROOT = Path(__file__).resolve().parent


def build(output: Path) -> None:
    messages = [excuse.get_excuse(i) for i in range(len(excuse.excuses))]
    if not messages or not all(isinstance(s, str) and s.strip() for s in messages):
        raise ValueError("Expected a nonempty list of nonblank excuses")

    assets = output / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    for name in ("index.html", "assets/app.js", "assets/clock.svg"):
        copyfile(ROOT / name, output / name)
    (assets / "excuses.json").write_text(
        json.dumps(messages, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    build(ROOT / "dist")

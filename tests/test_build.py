import json

import pytest

import excuse
from build import ROOT, build


def test_static_site(tmp_path):
    build(tmp_path)
    sources = {"index.html", "assets/app.js", "assets/clock.svg"}
    files = {
        p.relative_to(tmp_path).as_posix() for p in tmp_path.rglob("*") if p.is_file()
    }
    assert files == sources | {"assets/excuses.json"}
    for name in sources:
        assert (tmp_path / name).read_bytes() == (ROOT / name).read_bytes()
    data = (tmp_path / "assets/excuses.json").read_text(encoding="utf-8")
    assert json.loads(data) == excuse.excuses


@pytest.mark.parametrize("messages", [[], ["ok", "  "], [None]])
def test_invalid_data_fails_build(tmp_path, monkeypatch, messages):
    monkeypatch.setattr(excuse, "excuses", messages)
    with pytest.raises(ValueError, match="nonblank excuses"):
        build(tmp_path)
    assert not (tmp_path / "index.html").exists()

from pathlib import Path

import md_link_check as m


def test_finds_missing_and_outside_links(tmp_path: Path):
    (tmp_path / "a.md").write_text("[ok](b.md) [gone](c.md) [out](../x.md) [web](https://x.org)")
    (tmp_path / "b.md").write_text("hi")
    hrefs = sorted(h for _, h in m.broken_links(tmp_path))
    assert hrefs == ["../x.md (outside folder)", "c.md"]

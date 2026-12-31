"""Check the reference as Markdown without requiring MkDocs or a Telegram account."""

import json
from pathlib import Path
import shutil


def test_reference_preserves_guide_and_displays_html_examples(tmp_path, monkeypatch):
    root = Path(__file__).resolve().parents[1]
    monkeypatch.syspath_prepend(str(root / "scripts"))
    import build_docs

    reference = shutil.copytree(root / "docs" / "reference", tmp_path / "reference")
    index = reference / "index.md"
    intro = index.read_text(encoding="utf-8").strip()
    tool = {
        "name": "example",
        "description": 'Use <a href="...">text</a> and `<first_root>`.',
        "inputSchema": {"type": "object"},
    }
    commit = "1" * 40
    build_docs.write_reference(tmp_path, [tool], "", commit)

    listing = index.read_text(encoding="utf-8")
    assert intro and listing.startswith(intro)
    assert f"https://github.com/saksonovdev/telegram-mcp/tree/{commit}" in listing
    assert "[`example`](example.md)" in listing
    for page in (listing, (reference / "example.md").read_text(encoding="utf-8")):
        assert '&lt;a href="..."&gt;text&lt;/a&gt; and `<first_root>`' in page
    assert json.loads((reference / "tools.json").read_text(encoding="utf-8"))["tools"] == [tool]

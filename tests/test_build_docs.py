"""Check the reference as Markdown without requiring MkDocs or a Telegram account."""

from html import unescape
import json
from pathlib import Path
import shutil

from markdown_it import MarkdownIt
import pytest


@pytest.fixture
def builder(monkeypatch):
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "scripts"))
    import build_docs

    return build_docs


def test_reference_preserves_guide_and_displays_html_examples(tmp_path, builder):
    root = Path(__file__).resolve().parents[1]
    reference = shutil.copytree(root / "docs" / "reference", tmp_path / "reference")
    index = reference / "index.md"
    intro = index.read_text(encoding="utf-8").strip()
    tool = {
        "name": "example",
        "description": (
            'Use <a href="...">text</a> and `<first_root>`, ``<x>`body` & more</x>`` '
            "or ```<z>```. A stray ` must not hide <b>tags</b>."
        ),
        "inputSchema": {"type": "object"},
    }
    commit = "1" * 40
    builder.write_reference(tmp_path, [tool], "", commit)

    listing = index.read_text(encoding="utf-8")
    assert intro and listing.startswith(intro)
    assert f"https://github.com/saksonovdev/telegram-mcp/tree/{commit}" in listing
    assert "[`example`](example.md)" in listing
    markdown = MarkdownIt()
    for page in (listing, (reference / "example.md").read_text(encoding="utf-8")):
        assert '&lt;a href="..."&gt;text&lt;/a&gt; and `<first_root>`' in page
        html = markdown.render(page)
        assert "<code>&lt;first_root&gt;</code>" in html
        assert "<code>&lt;x&gt;`body` &amp; more&lt;/x&gt;</code>" in html
        assert "<code>&lt;z&gt;</code>" in html
        assert "&lt;b&gt;tags&lt;/b&gt;" in html
    assert json.loads((reference / "tools.json").read_text(encoding="utf-8"))["tools"] == [tool]


def test_index_escapes_incomplete_code_spans(builder):
    tool = {"description": "Use ``<a> &\n<b>`` then \\`<i>\\`."}
    summary = MarkdownIt().render(builder.tool_description(tool, summary=True))
    assert "&lt;a&gt; &amp;" in summary
    assert unescape(summary).strip() == "<p>Use ``<a> &</p>"
    assert builder.tool_description(tool) == "Use ``<a> &\n<b>`` then \\`&lt;i&gt;\\`."


def test_unmatched_backticks_do_not_hide_html_or_consume_the_next_paragraph(builder):
    tool = {"description": "A stray ` and <b>text</b>.\n  \nThen `<i>` and ``<first_root>``."}
    html = MarkdownIt().render(builder.tool_description(tool))
    assert "&lt;b&gt;text&lt;/b&gt;" in html
    assert "<code>&lt;i&gt;</code> and <code>&lt;first_root&gt;</code>" in html

    # Python-Markdown can interpret part of a longer opening run as a delimiter.
    mismatch = builder.tool_description({"description": "Incomplete ``<b>`."})
    assert "`" not in mismatch
    assert unescape(mismatch) == "Incomplete ``<b>`."

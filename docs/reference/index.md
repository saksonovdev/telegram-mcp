# MCP tools

The standalone server registers tools for both reading and writing. Check [tool and data access](../configuration.md#tool-and-data-access) before connecting a client.

For `get_messages` and `get_message_by_url`, see the [message examples and output limits](../messages.md).

To get the full list and JSON schemas for a particular checkout, run this from its root with Python 3.11+ and [uv](https://docs.astral.sh/uv/getting-started/installation/). The build uses an in-memory session and requires no Telegram credentials.

```sh
uv run --locked --no-dev --group docs python scripts/build_docs.py
```

The build adds the tool list to `site/reference/index.html` and writes the schemas to `site/reference/tools.json`. The source tree contains only this introduction.

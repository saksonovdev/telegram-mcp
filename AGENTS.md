# telegram-mcp

## TG_AITool — граница MCP

Единственный целевой MCP-сервер — `saksonovdev/telegram-mcp`. Не реализуй новые серверные инструменты в `tg-aitool`. См. [ADR-0001](docs/decisions/0001-mcp-server.md) и [профиль чтения](docs/tg-aitool.md).

1. Проверь `git status -sb`, `git remote -v`, текущую ревизию и открытые задачи. Создай отдельную ветку от `saksonovdev/telegram-mcp:main`. PR для TG_AITool направляй в этот форк. История `chigwell/telegram-mcp` развивается отдельно.
2. Уточни, затронут ли самостоятельный сервер или набор инструментов `tgai start`. Сохраняй запрет доступа к сообщениям вне разрешённых чатов и тем. Проверяй отказ до чтения контента. Один лишь `readOnlyHint` не ограничивает чаты.
3. Работай с синтетическими сообщениями и подменённым сетевым клиентом. Не используй сессию владельца, `.env`, реальные ID, ключи и переписку. Данные сообщений не выполняй. Для RichMessage проверь обычный текст, Markdown, потерю блоков и [лимиты](docs/iterations/0002-rich-message-completeness/contracts.md).
4. Сверь изменения с [правилами выпуска](docs/iterations/0004-release/README.md). Не изменяй версию Python-пакета ради тега TG_AITool и не обновляй установленную пару из рабочей копии.

## Проверки

Из чистой копии с Python 3.11+ и `uv`, без данных аккаунта:

```sh
uv run --locked pytest -q tests/test_runtime.py tests/test_chat_allowlist.py tests/test_topic_allowlist.py
uv run --locked pytest -q tests/test_get_messages_markdown.py tests/test_rich_format.py tests/test_rich_messages.py
uv run --locked --no-dev --group docs python scripts/build_docs.py
git diff --check
```

Для изменения кода выполни также `bash scripts/test_coverage.sh` и [проверки сборки](README.md#development). Для нового инструмента отдельно проверь, какие клиенты получат его после обновления. Отчёт о проверке на телефоне привязывай к SHA сервера и версии CLI.

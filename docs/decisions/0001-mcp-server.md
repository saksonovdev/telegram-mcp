# ADR-0001. Граница MCP-сервера

Серверные инструменты, проверка доступа и форматирование сообщений реализуются в `saksonovdev/telegram-mcp`. Клиент может ограничить набор инструментов через `TELEGRAM_EXPOSED_TOOLS`. Доступ к чату и теме сервер проверяет отдельно.

[Решение о разделении сервера и CLI](https://github.com/saksonovdev/tg-aitool/blob/main/docs/decisions/0001-mcp-server.md) ведётся в `tg-aitool`.

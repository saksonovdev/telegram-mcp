# Изменения форка telegram-mcp

Базовая версия — [chigwell/telegram-mcp v3.5.96](https://github.com/chigwell/telegram-mcp/releases/tag/v3.5.96). Зависимости и версия Python-пакета совпадают с upstream. [Версии CLI и соответствующие ревизии сервера](https://github.com/saksonovdev/tg-aitool/blob/main/CHANGELOG.md) указаны в `tg-aitool`.

## Чтение сообщений

- [`get_message_by_url`](https://github.com/saksonovdev/telegram-mcp/pull/11) читает один пост по прямой ссылке. До запроса нужен подтверждённый числовой ID канала или супергруппы с доступом ко всему чату. [Примеры и ответы](docs/messages.md).
- `get_messages` принимает `rich_format="markdown"` для структурированных постов. По умолчанию сохраняется `plain`. [Маркеры потерь и лимиты](docs/iterations/0002-rich-message-completeness/contracts.md) · [Предложение в upstream](https://github.com/chigwell/telegram-mcp/pull/739).
- Для [страниц длиннее 100 сообщений](https://github.com/saksonovdev/telegram-mcp/pull/8) сервер определяет точку начала один раз после проверки доступа. Если история закончилась, он возвращает пустую страницу без повторного запроса со смещением.

## Справочник и сборка

- [Справочник инструментов](docs/reference/index.md) собирается из реестра текущей ревизии. HTML-примеры в описаниях отображаются как текст. [Исправление для upstream](https://github.com/chigwell/telegram-mcp/pull/738).
- В форке автоматическая публикация релиза и документации upstream отключена. [Проверки совместимости](docs/iterations/0004-release/README.md) выполняются до выбора ревизии клиентом.

# Развитие форка telegram-mcp

| Направление | Что проверить |
|---|---|
| Чтение по ссылке | [Точечный запрос](docs/messages.md) проходит только при подтверждённом доступе ко всему чату. Для ссылок на темы и комментарии нужен отдельный контракт. |
| RichMessage | При обновлении Telethon сверять новые типы с [матрицей блоков](docs/iterations/0002-rich-message-completeness/coverage.md) и сообщать о потерях. |
| Синхронизация с upstream | Сравнивать схемы инструментов и проверять порядок сообщений, границы страниц и отказ до чтения контента. |

[Задачи сервера](https://github.com/saksonovdev/telegram-mcp/issues) · [Изменения форка](CHANGELOG.md) · [План выпусков TG_AITool](https://github.com/saksonovdev/tg-aitool/blob/main/ROADMAP.md)

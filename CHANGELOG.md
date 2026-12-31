# История изменений

## В разработке

- `get_messages`: при размере страницы больше 100 и page > 1 однократно пропустить предыдущие страницы. Проверить порядок ID в обычном чате и теме в обоих форматах. Не менять точечное чтение, права или лимиты. Релиз 0.1.0 остаётся на прежнем SHA.

## [TG_AITool v0.1.0](https://github.com/saksonovdev/tg-aitool/releases/tag/v0.1.0) · 30.12.2026

В [манифесте пары](https://github.com/saksonovdev/tg-aitool/blob/v0.1.0/release.json) закреплён сервер `9eab66007d5e`. Версия Python-пакета отслеживается отдельно.

- `get_messages` сохраняет `plain` по умолчанию. В режиме `markdown` структурированные посты передаются с [диагностикой потерь и ограничениями](docs/iterations/0002-rich-message-completeness/contracts.md).
- В [профиле Termux](docs/tg-aitool.md) проверены шесть инструментов чтения после перезапуска, отказ без токена и отказ для чата вне списка. [Результат проверки](https://github.com/saksonovdev/telegram-mcp/issues/4).
- Известное ограничение: на второй и следующих страницах `get_messages` с `page_size > 100` возможны [пропуски сообщений](https://github.com/saksonovdev/telegram-mcp/issues/6).

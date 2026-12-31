# История изменений

## [TG_AITool v0.1.1](https://github.com/saksonovdev/tg-aitool/releases/tag/v0.1.1) · 01.01.2027

В [манифесте пары](https://github.com/saksonovdev/tg-aitool/blob/v0.1.1/release.json) закреплён сервер `204a481d5d64226687929708cb8a98c5c04f03b9`. Версия Python-пакета отслеживается отдельно.

- `get_messages` исправлен для страниц длиннее 100 сообщений ([PR #8](https://github.com/saksonovdev/telegram-mcp/pull/8)): якорь ставится после проверки доступа, порядок сохраняется для `plain`, `markdown` и тем.
- Документация профиля TG_AITool, справочник инструментов и формы отчёта обновлены в [PR #7](https://github.com/saksonovdev/telegram-mcp/pull/7).

## [TG_AITool v0.1.0](https://github.com/saksonovdev/tg-aitool/releases/tag/v0.1.0) · 30.12.2026

В [манифесте пары](https://github.com/saksonovdev/tg-aitool/blob/v0.1.0/release.json) закреплён сервер `9eab66007d5e`. Версия Python-пакета отслеживается отдельно.

- `get_messages` сохраняет `plain` по умолчанию. В режиме `markdown` структурированные посты передаются с [диагностикой потерь и ограничениями](docs/iterations/0002-rich-message-completeness/contracts.md).
- В [профиле Termux](docs/tg-aitool.md) проверены шесть инструментов чтения после перезапуска, отказ без токена и отказ для чата вне списка. [Результат проверки](https://github.com/saksonovdev/telegram-mcp/issues/4).
- Известное ограничение: на второй и следующих страницах `get_messages` с `page_size > 100` возможны [пропуски сообщений](https://github.com/saksonovdev/telegram-mcp/issues/6).

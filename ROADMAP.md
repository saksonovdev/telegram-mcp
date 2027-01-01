# TG_AITool — план выпусков

Версии относятся к продукту, а не к одноимённому пакету Python. [Правила совместимости и обновления](docs/iterations/0004-release/README.md).

| Версия | Критерий готовности |
|---|---|
| [0.1.2](CHANGELOG.md) | Выпущена пара с `c78fdeb`: upstream 3.5.96 и сохранённые изменения форка. |
| [0.1.1](CHANGELOG.md) | Выпущена пара с `204a481`. Большие страницы `get_messages` исправлены в #8; [проверка чтения в v0.1.0](https://github.com/saksonovdev/telegram-mcp/issues/4) относится к `9eab660`. |
| 0.1.0 | Пара для чтения с `9eab660`. |
| 0.2.0 | [Чтение одного сообщения по ссылке](https://github.com/saksonovdev/telegram-mcp/issues/3) с проверкой R и темы |
| 0.3.0 | Отзыв доступа без перезапуска, диагностика и восстановление процесса |
| 0.4.0 | W независимо от R, неизменное предложение и однократное подтверждение владельцем |
| 1.0.0 | Стабильный контракт, миграция, восстановление и приёмка на чистом устройстве |

Исправление [порядка сообщений на больших страницах](https://github.com/saksonovdev/telegram-mcp/issues/6) вошло в v0.1.1 вместе с ревизией [`204a481`](https://github.com/saksonovdev/telegram-mcp/pull/8).

[Этапы сервера](https://github.com/saksonovdev/telegram-mcp/milestones) · [План CLI](https://github.com/saksonovdev/tg-aitool/blob/main/ROADMAP.md)

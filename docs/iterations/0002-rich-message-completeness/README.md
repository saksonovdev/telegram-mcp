# 0002. Чтение RichMessage без скрытых потерь

**Статус:** `get_messages` с `rich_format="markdown"` входит в TG_AITool v0.1.0. Для `9eab660` зафиксирована [проверка чтения в Termux ARM64](https://github.com/saksonovdev/telegram-mcp/issues/4). Полная матрица проверяется на фикстурах. Основание: [ADR-0001](../../decisions/0001-mcp-server.md).

1. [Исходное поведение и границы](specification.md)
2. [Инвентаризация схемы и матрица](coverage.md)
3. [Контракт результата](contracts.md)
4. [Приёмка, поставка и откат](acceptance.md)

Обычный текст остаётся форматом по умолчанию. [Явный выбор Markdown](../../tg-aitool.md) позволяет получить диагностику без изменения ответов для остальных клиентов.

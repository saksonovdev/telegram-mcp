# Telegram MCP documentation

**Android, Termux, RikkaHub:** [подключение и шесть инструментов чтения](tg-aitool.md) · [архитектура TG_AITool](decisions/0001-mcp-server.md).

<div class="docs-intro" markdown="1">

The standalone server can read and search conversations, send messages, and work with files and media. Review access limits before connecting a client.

[Get started](getting-started.md){ .docs-action .docs-action-primary }
[Explore MCP tools](reference/index.md){ .docs-action .docs-action-secondary }

</div>

## Configure your server

<div class="docs-options" markdown="1">
<section class="docs-option" markdown="1">

### Connect a client

Use stdio for a local client or Streamable HTTP for a shared server.

[Choose a transport →](configuration.md#transports)

</section>
<section class="docs-option" markdown="1">

### Control access

Scope which chats, folders, and MCP tools your client can use.

[Set access limits →](configuration.md#tool-and-data-access)

</section>
</div>

## Чтение структурированных сообщений

Для `get_messages` задайте `rich_format="markdown"`. По умолчанию остаётся `plain`. См. [пример вызова и маркеры потерь](tg-aitool.md) и [спецификацию RichMessage](iterations/0002-rich-message-completeness/README.md).

# Матрица схемы Telethon 1.46.0

Инвентаризация по `typing.get_args` локальной библиотеки. Это перечень вариантов двух объединений, **не процент успешных тестов**. Вспомогательные типы строк таблиц, подписей и пунктов списка считаются отдельно. Стратегия — цель первой итерации, не описание текущей поддержки.

## TypePageBlock: 41

| Тип | Целевая стратегия |
|---|---|
| `PageBlockUnsupported` | Явный fallback и partial; сохранить доступный текст |
| `PageBlockTitle` | Текст и порядок |
| `PageBlockSubtitle` | Текст и порядок |
| `PageBlockAuthorDate` | Явный fallback и partial; сохранить доступный текст |
| `PageBlockHeader` | Текст и порядок |
| `PageBlockSubheader` | Текст и порядок |
| `PageBlockParagraph` | Текст и порядок |
| `PageBlockPreformatted` | Структура Markdown |
| `PageBlockFooter` | Текст и порядок |
| `PageBlockDivider` | Структурный разделитель или якорь |
| `PageBlockAnchor` | Структурный разделитель или якорь |
| `PageBlockList` | Структура Markdown |
| `PageBlockBlockquote` | Структура Markdown |
| `PageBlockPullquote` | Явный fallback и partial; сохранить доступный текст |
| `PageBlockPhoto` | Подпись, вложенные блоки или alt; без скачивания |
| `PageBlockVideo` | Подпись, вложенные блоки или alt; без скачивания |
| `PageBlockCover` | Подпись, вложенные блоки или alt; без скачивания |
| `PageBlockEmbed` | Явный fallback и partial; сохранить доступный текст |
| `PageBlockEmbedPost` | Явный fallback и partial; сохранить доступный текст |
| `PageBlockCollage` | Подпись, вложенные блоки или alt; без скачивания |
| `PageBlockSlideshow` | Подпись, вложенные блоки или alt; без скачивания |
| `PageBlockChannel` | Явный fallback и partial; сохранить доступный текст |
| `PageBlockAudio` | Подпись, вложенные блоки или alt; без скачивания |
| `PageBlockKicker` | Текст и порядок |
| `PageBlockTable` | Структура Markdown |
| `PageBlockOrderedList` | Структура Markdown |
| `PageBlockDetails` | Структура Markdown |
| `PageBlockRelatedArticles` | Явный fallback и partial; сохранить доступный текст |
| `PageBlockMap` | Явный fallback и partial; сохранить доступный текст |
| `PageBlockHeading1` | Markdown H1 |
| `PageBlockHeading2` | Markdown H2 |
| `PageBlockHeading3` | Markdown H3 |
| `PageBlockHeading4` | Markdown H4 |
| `PageBlockHeading5` | Markdown H5 |
| `PageBlockHeading6` | Markdown H6 |
| `PageBlockMath` | Источник формулы без исполнения |
| `PageBlockThinking` | Явный fallback и partial; сохранить доступный текст |
| `InputPageBlockMap` | Явный fallback и partial; сохранить доступный текст |
| `PageBlockBlockquoteBlocks` | Структура Markdown |
| `PageBlockButtonRow` | Явный fallback и partial; сохранить доступный текст |
| `PageBlockDocument` | Подпись, вложенные блоки или alt; без скачивания |

## TypeRichText: 32

| Тип | Целевая стратегия |
|---|---|
| `TextEmpty` | Текст и порядок |
| `TextPlain` | Текст и порядок |
| `TextBold` | Структура Markdown |
| `TextItalic` | Структура Markdown |
| `TextUnderline` | Явный fallback и partial; сохранить доступный текст |
| `TextStrike` | Структура Markdown |
| `TextFixed` | Структура Markdown |
| `TextUrl` | Структура Markdown |
| `TextEmail` | Явный fallback и partial; сохранить доступный текст |
| `TextConcat` | Текст и порядок |
| `TextSubscript` | Явный fallback и partial; сохранить доступный текст |
| `TextSuperscript` | Явный fallback и partial; сохранить доступный текст |
| `TextMarked` | Явный fallback и partial; сохранить доступный текст |
| `TextPhone` | Явный fallback и partial; сохранить доступный текст |
| `TextImage` | Явный fallback и partial; сохранить доступный текст |
| `TextAnchor` | Явный fallback и partial; сохранить доступный текст |
| `TextMath` | Источник формулы без исполнения |
| `TextCustomEmoji` | Подпись, вложенные блоки или alt; без скачивания |
| `TextSpoiler` | Явный fallback и partial; сохранить доступный текст |
| `TextMention` | Явный fallback и partial; сохранить доступный текст |
| `TextHashtag` | Явный fallback и partial; сохранить доступный текст |
| `TextBotCommand` | Явный fallback и partial; сохранить доступный текст |
| `TextCashtag` | Явный fallback и partial; сохранить доступный текст |
| `TextAutoUrl` | Явный fallback и partial; сохранить доступный текст |
| `TextAutoEmail` | Явный fallback и partial; сохранить доступный текст |
| `TextAutoPhone` | Явный fallback и partial; сохранить доступный текст |
| `TextBankCard` | Явный fallback и partial; сохранить доступный текст |
| `TextMentionName` | Явный fallback и partial; сохранить доступный текст |
| `TextDate` | Явный fallback и partial; сохранить доступный текст |
| `TextDiff` | Явный fallback и partial; сохранить доступный текст |
| `TextButton` | Явный fallback и partial; сохранить доступный текст |
| `TextTonAddress` | Явный fallback и partial; сохранить доступный текст |

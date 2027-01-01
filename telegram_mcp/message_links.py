"""Parse direct Telegram message addresses locally, without following links."""

import re

# These routes can look like a username followed by a numeric post ID.
RESERVED_LINK_PATHS = frozenset(
    {
        "addemoji",
        "addlist",
        "addstickers",
        "addstyle",
        "addtheme",
        "auction",
        "boost",
        "call",
        "confirmphone",
        "contact",
        "giftcode",
        "invoice",
        "joinchat",
        "login",
        "newbot",
        "oauth",
        "proxy",
        "setlanguage",
        "share",
        "socks",
    }
)

# https://core.telegram.org/api/bots/ids#supergroup-channel-ids (excludes monoforums).
MAX_CHANNEL_ID = 997_852_516_352
_CHANNEL_OFFSET = 1_000_000_000_000
MAX_MESSAGE_ID = 2**31 - 1
_MESSAGE_LINK = re.compile(
    r"(?i:https://t\.me/)"
    r"(?:(?P<name>[a-zA-Z]\w{2,30}[a-zA-Z0-9])|c/(?P<channel>[1-9][0-9]{0,11}))"
    r"/(?P<message>[1-9][0-9]{0,9})",
    re.ASCII,
)


def is_marked_channel_id(value: int | str) -> bool:
    """Only numeric grants in the signed channel/supergroup range can authorize a post."""
    return isinstance(value, int) and -_CHANNEL_OFFSET - MAX_CHANNEL_ID <= value < -_CHANNEL_OFFSET


def parse_message_link(url: str) -> tuple[str | int, int] | None:
    """Return an @username or marked channel ID, and one positive message ID."""
    match = _MESSAGE_LINK.fullmatch(url)
    if not match:
        return None
    message_id = int(match["message"])
    if message_id > MAX_MESSAGE_ID:
        return None
    if match["name"]:
        name = match["name"].lower()
        if "__" in name or name in RESERVED_LINK_PATHS:
            return None
        return "@" + name, message_id
    channel_id = int(match["channel"])
    if channel_id > MAX_CHANNEL_ID:
        return None
    return -(_CHANNEL_OFFSET + channel_id), message_id

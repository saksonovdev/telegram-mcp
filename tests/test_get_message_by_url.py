"""An exact Telegram link is an address. Only the selected account's policy grants access."""

from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest
from telethon import TelegramClient, errors, functions, types
from telethon.sessions import StringSession

from telegram_mcp import folder_allowlist, runtime
from telegram_mcp.message_links import parse_message_link
from telegram_mcp.tools import messages

DATE = datetime(2020, 1, 1, tzinfo=timezone.utc)
CHAT = -1000000001001
PUBLIC = "https://t.me/Example_News/42"
PRIVATE = "https://t.me/c/1001/42"
TOOL = "get_message_by_url"
DENIED = "restricted by privacy policy"


def channel(channel_id=1001, username="example_news", access_hash=1, **flags):
    return types.Channel(
        id=channel_id,
        title="Example",
        photo=types.ChatPhotoEmpty(),
        date=DATE,
        username=username,
        access_hash=access_hash,
        **flags,
    )


def post(message_id=42, text="old post", **kwargs):
    return types.Message(
        id=message_id, peer_id=types.PeerChannel(1001), date=DATE, message=text, **kwargs
    )


class FakeTelegram:
    def __init__(self):
        self.entity = channel(broadcast=True)
        self.get_entity = AsyncMock(return_value=self.entity)
        self.get_messages = AsyncMock(return_value=[post()])
        self.get_dialogs = AsyncMock(side_effect=AssertionError("unexpected dialog scan"))


@pytest.fixture
def client(monkeypatch):
    cl = FakeTelegram()
    monkeypatch.setattr(runtime, "clients", {"default": cl})
    monkeypatch.setattr(runtime, "ALLOWED_CHAT_IDS", None)
    monkeypatch.setattr(messages, "ensure_connected", AsyncMock())
    monkeypatch.setenv("TELEGRAM_ALLOWED_CHAT_IDS", str(CHAT))
    monkeypatch.delenv("TELEGRAM_ALLOWED_FOLDERS", raising=False)
    monkeypatch.delenv("TELEGRAM_BLOCKED_CHAT_IDS", raising=False)
    monkeypatch.setenv("TELEGRAM_TRANSCRIBE", "off")
    return cl


@pytest.mark.asyncio
@pytest.mark.parametrize("url", [PUBLIC, PRIVATE, "HTTPS://T.ME/example_news/42"])
async def test_exact_old_message_via_mcp(client, url, javascript_client):
    result = await javascript_client(TOOL, url=url)
    assert result.startswith("ID: 42 |")
    assert "Date: 2020-01-01" in result and result.endswith("Message: old post")
    client.get_entity.assert_awaited_once_with(CHAT if url == PRIVATE else "@example_news")
    client.get_messages.assert_awaited_once_with(client.entity, ids=[42])
    client.get_dialogs.assert_not_awaited()


def test_link_id_boundaries():
    assert parse_message_link("https://t.me/c/1/1") == (-1000000000001, 1)
    assert parse_message_link("https://t.me/c/997852516352/2147483647") == (
        -1997852516352,
        2147483647,
    )
    assert parse_message_link("https://t.me/Abc1/42") == ("@abc1", 42)


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "url",
    [
        "",
        "http://t.me/example_news/42",
        "https://t.me.invalid/example_news/42",
        "https://t.me@other.invalid/example_news/42",
        "https://other.invalid@t.me/example_news/42",
        "https://t.me:443/example_news/42",
        "https://t.me./example_news/42",
        "https://t.mе/example_news/42",  # Cyrillic e
        "https://t.\nme/example_news/42",
        "https://t.me/%65xample_news/42",
        "https://t.me/example_news%2f42",
        "https://t.me/12345/42",
        "https://t.me/@example_news/42",
        "https://t.me/example__news/42",
        "https://t.me/_example/42",
        "https://t.me/example_/42",
        "https://t.me/" + "a" * 33 + "/42",
        "https://t.me/share/42",
        "https://t.me/Login/42",
        "https://t.me/joinchat/42",
        "https://t.me/+example_news/42",
        "https://t.me/s/example_news/42",
        "https://t.me/example_news/7/42",
        "https://t.me/c/1001/7/42",
        "https://t.me/c/42",
        "https://t.me/c/0/42",
        "https://t.me/c/01001/42",
        "https://t.me/c/-1000000001001/42",
        "https://t.me/c/997852516353/42",
        "https://t.me/c/1001/0",
        "https://t.me/c/1001/042",
        "https://t.me/c/1001/-1",
        "https://t.me/c/1001/٤٢",
        "https://t.me/c/1001/2147483648",
        pytest.param("https://t.me/c/1001/" + "9" * 5000, id="oversized_id"),
        PUBLIC + "?comment=7",
        PUBLIC + "?",
        PRIVATE + "?thread=7",
        PRIVATE + "#post",
        PRIVATE + "/",
        PUBLIC + "\n",
    ],
)
async def test_invalid_or_ambiguous_link_never_contacts_telegram(client, url):
    result = await messages.get_message_by_url(url)
    assert result.startswith("Invalid Telegram message URL")
    messages.ensure_connected.assert_not_awaited()
    client.get_entity.assert_not_awaited()
    client.get_messages.assert_not_awaited()


@pytest.mark.asyncio
@pytest.mark.parametrize("url", [PUBLIC, PRIVATE])
@pytest.mark.parametrize("grant", ["", "@example_news", "1001", "-1001", f"{CHAT}:7"])
async def test_numeric_whole_channel_permission_required(client, monkeypatch, url, grant):
    monkeypatch.setenv("TELEGRAM_ALLOWED_CHAT_IDS", grant)
    assert DENIED in await messages.get_message_by_url(url)
    client.get_messages.assert_not_awaited()
    if url == PRIVATE or grant != f"{CHAT}:7":
        client.get_entity.assert_not_awaited()


@pytest.mark.asyncio
async def test_no_policy_and_no_message_have_different_results(client, monkeypatch):
    monkeypatch.delenv("TELEGRAM_ALLOWED_CHAT_IDS")
    denied = await messages.get_message_by_url(PUBLIC)
    assert DENIED in denied
    client.get_entity.assert_not_awaited()
    client.get_messages.assert_not_awaited()
    monkeypatch.setenv("TELEGRAM_ALLOWED_CHAT_IDS", str(CHAT))
    for missing in ([], [None], [types.MessageEmpty(id=42, peer_id=None)]):
        client.get_messages.return_value = missing
        assert await messages.get_message_by_url(PUBLIC) == "Not found: [42]"


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "exc", [errors.MsgIdInvalidError, errors.MessageIdInvalidError, errors.MessageIdsEmptyError]
)
async def test_invalid_post_rpc_means_missing_only_after_authorization(client, exc):
    client.get_entity.side_effect = exc(request=None)
    assert DENIED in await messages.get_message_by_url(PRIVATE)
    client.get_messages.assert_not_awaited()
    client.get_entity.side_effect = None
    client.get_messages.side_effect = exc(request=None)
    assert await messages.get_message_by_url(PRIVATE) == "Not found: [42]"


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "exc",
    [
        errors.ChannelPrivateError,
        errors.UserBannedInChannelError,
        errors.FrozenParticipantMissingError,
    ],
)
async def test_telegram_access_error_discloses_no_post_status(client, exc):
    client.get_messages.side_effect = exc(request=None)
    result = await messages.get_message_by_url(PRIVATE)
    assert DENIED in result and "Not found" not in result and "42" not in result


@pytest.mark.asyncio
@pytest.mark.parametrize("url", [PUBLIC, PRIVATE])
@pytest.mark.parametrize("blocked", [str(CHAT), "@Example_News", "other_name"])
async def test_blocklist_wins_before_content(client, monkeypatch, url, blocked):
    monkeypatch.setenv("TELEGRAM_BLOCKED_CHAT_IDS", blocked)
    client.entity.usernames = [types.Username("other_name", active=False)]
    result = await messages.get_message_by_url(url)
    assert DENIED in result and "old post" not in result and "42" not in result
    client.get_messages.assert_not_awaited()


@pytest.mark.asyncio
async def test_topic_limit_does_not_probe_post_or_general(client, monkeypatch):
    client.entity.forum = True
    monkeypatch.setenv("TELEGRAM_ALLOWED_CHAT_IDS", f"{CHAT}:1,{CHAT}:7,-1000000002002")
    assert DENIED in await messages.get_message_by_url(PUBLIC)
    client.get_messages.assert_not_awaited()
    monkeypatch.setenv("TELEGRAM_ALLOWED_CHAT_IDS", str(CHAT))
    client.get_messages.return_value = [
        post(reply_to=types.MessageReplyHeader(forum_topic=True, reply_to_msg_id=7))
    ]
    assert "topic 7" in await messages.get_message_by_url(PRIVATE)
    client.get_messages.assert_awaited_once_with(client.entity, ids=[42])


@pytest.mark.asyncio
@pytest.mark.parametrize("url", [PUBLIC, PRIVATE])
@pytest.mark.parametrize("grant", [f"{CHAT}:7,@example_news", f"{CHAT},@other_name:7"])
async def test_name_and_id_cannot_bypass_a_topic_limit(client, monkeypatch, url, grant):
    monkeypatch.setenv("TELEGRAM_ALLOWED_CHAT_IDS", grant)
    client.entity.usernames = [types.Username("other_name", active=True)]
    assert DENIED in await messages.get_message_by_url(url)
    client.get_messages.assert_not_awaited()


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "entity",
    [
        channel(2002),
        channel(True),
        channel(username="renamed"),
        channel(username=None, usernames=[types.Username("example_news", active=False)]),
        channel(access_hash=None),
        channel(min=True),
        channel(monoforum=True),
        types.User(id=1001, username="example_news"),
        types.ChannelForbidden(id=1001, access_hash=1, title="Example"),
        None,
    ],
)
async def test_public_identity_must_be_verified_before_read(client, entity):
    client.get_entity.return_value = entity
    assert DENIED in await messages.get_message_by_url(PUBLIC)
    client.get_messages.assert_not_awaited()


@pytest.mark.asyncio
async def test_private_link_matches_exact_channel_even_if_both_allowed(client, monkeypatch):
    monkeypatch.setenv("TELEGRAM_ALLOWED_CHAT_IDS", f"{CHAT},-1000000002002")
    client.get_entity.return_value = channel(2002)
    assert DENIED in await messages.get_message_by_url(PRIVATE)
    client.get_messages.assert_not_awaited()


@pytest.mark.asyncio
async def test_public_collectible_username_and_no_alias_fallback(client, monkeypatch):
    client.entity.username = None
    client.entity.usernames = [types.Username("Example_News", active=True)]
    monkeypatch.setattr(runtime, "apply_alias", lambda _: pytest.fail("link used a local alias"))
    assert "old post" in await messages.get_message_by_url(PUBLIC)
    client.get_entity.side_effect = ValueError("unresolvable private name")
    result = await messages.get_message_by_url(PUBLIC)
    assert DENIED in result and "unresolvable" not in result
    client.get_dialogs.assert_not_awaited()
    assert client.get_messages.await_count == 1


@pytest.mark.asyncio
async def test_selected_account_uses_its_own_numeric_folder_grants(client, monkeypatch):
    other = FakeTelegram()
    monkeypatch.setattr(runtime, "clients", {"team_a": client, "other": other})
    monkeypatch.delenv("TELEGRAM_ALLOWED_CHAT_IDS")
    monkeypatch.setenv("TELEGRAM_ALLOWED_FOLDERS", "5")
    monkeypatch.setattr(folder_allowlist, "_members", {"team_a": frozenset({CHAT})})
    result = await messages.get_message_by_url(PUBLIC)
    assert "account" in result and "required" in result
    assert "unknown account" in await messages.get_message_by_url(PUBLIC, account="missing")
    client.get_entity.assert_not_awaited()
    assert DENIED in await messages.get_message_by_url(PUBLIC, account="other")
    other.get_entity.assert_not_awaited()
    other.get_messages.assert_not_awaited()
    assert "old post" in await messages.get_message_by_url(PUBLIC, account="Team-A")
    client.get_messages.assert_awaited_once_with(client.entity, ids=[42])


@pytest.mark.asyncio
@pytest.mark.parametrize("revoke", ["resolve", "read", "missing"])
async def test_revoked_permission_withholds_content(client, monkeypatch, revoke):
    async def revoke_and_return(*args, **kwargs):
        monkeypatch.setenv("TELEGRAM_ALLOWED_CHAT_IDS", "")
        if revoke == "missing":
            raise errors.MsgIdInvalidError(request=None)
        return client.entity if revoke == "resolve" else [post()]

    call = client.get_entity if revoke == "resolve" else client.get_messages
    call.side_effect = revoke_and_return
    result = await messages.get_message_by_url(PUBLIC)
    assert DENIED in result and "old post" not in result
    assert client.get_messages.await_count == int(revoke != "resolve")


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "peer", [types.PeerUser(1001), types.PeerChat(1001), types.PeerChannel(2002), None]
)
async def test_unrelated_or_unidentified_message_is_never_rendered(client, monkeypatch, peer):
    client.get_messages.return_value[0].peer_id = peer
    monkeypatch.setattr(messages, "format_message_line", lambda *a, **k: pytest.fail("rendered"))
    result = await messages.get_message_by_url(PRIVATE)
    assert DENIED in result and "old post" not in result


@pytest.mark.asyncio
async def test_wrong_id_or_ambiguous_reply_cannot_return_a_neighbour(client):
    for rows in ([post(43)], [post(42), post(43)], [post(42), post(42)], [SimpleNamespace(id=42)]):
        client.get_messages.return_value = rows
        assert DENIED in await messages.get_message_by_url(PUBLIC)


@pytest.mark.asyncio
async def test_same_line_as_exact_read_without_fetching_related_data(client, monkeypatch):
    msg = post(
        text="report\nsummary",
        entities=[types.MessageEntityTextUrl(0, 6, "https://example.invalid/report")],
        reply_to=types.MessageReplyHeader(reply_to_msg_id=7),
        edit_date=DATE,
    )
    client.get_messages.return_value = [msg]
    monkeypatch.setattr(messages, "resolve_entity", AsyncMock(return_value=client.entity))
    expected = await messages.get_messages(CHAT, message_ids=[42], rich_format="markdown")
    assert "reply to 7" in expected and "edited" in expected and "example.invalid" in expected
    monkeypatch.setattr(messages, "topics_for_messages", AsyncMock())
    monkeypatch.setattr(messages.transcription, "prefetch_transcripts", AsyncMock())
    assert await messages.get_message_by_url(PUBLIC) == expected
    messages.topics_for_messages.assert_not_awaited()
    messages.transcription.prefetch_transcripts.assert_not_awaited()


@pytest.mark.asyncio
async def test_preserves_markdown_metadata_and_loss_flags_without_extra_reads(client):
    class PageBlockFuture:
        text = types.TextPlain("fallback")

    blocks = [types.PageBlockHeading1(types.TextPlain("Report")), PageBlockFuture()]
    rich = types.RichMessage(blocks, [], [])
    msg = post(text="", rich_message=rich, grouped_id=123)
    client.get_messages.return_value = [msg]
    result = await messages.get_message_by_url(PRIVATE)
    assert "album:123" in result and "# Report" in result and "fallback" in result
    assert "rich | partial | unsupported=PageBlockFuture" in result
    blocks.append(types.PageBlockParagraph(types.TextPlain("X" * 100000)))
    result = await messages.get_message_by_url(PUBLIC)
    assert "partial | truncated" in result and result.endswith("[truncated]")
    msg.message = "caption"
    result = await messages.get_message_by_url(PUBLIC)
    assert result.endswith("Message: caption") and "Report" not in result
    assert client.get_messages.await_count == 3


@pytest.mark.asyncio
async def test_response_limit_keeps_the_truncation_notice_instead_of_a_partial_line(
    client, monkeypatch
):
    monkeypatch.setattr(messages.rich_renderer, "MAX_RESPONSE", 60)
    result = await messages.get_message_by_url(PRIVATE)
    assert result.startswith("partial | truncated") and len(result) <= 60
    assert "old post" not in result


@pytest.mark.asyncio
@pytest.mark.parametrize("stage", ["get_entity", "get_messages"])
async def test_telegram_wait_is_not_reported_as_missing(client, stage):
    getattr(client, stage).side_effect = errors.FloodWaitError(request=None, capture=36)
    result = await messages.get_message_by_url(PUBLIC)
    assert "36 seconds" in result and "Not found" not in result


def test_registration_and_exposure(monkeypatch):
    manager = runtime.mcp._tool_manager
    tools = {t.name: t for t in manager.list_tools()}
    assert tools[TOOL].annotations.readOnlyHint
    assert runtime.category_for_tool(TOOL) == "history"
    profile = "get_messages,list_chats,search_messages,list_messages,get_history,get_chat"
    for mode in ("all", "read-only", "none+" + TOOL, "none+" + profile):
        monkeypatch.setattr(manager, "_tools", tools.copy())
        runtime._apply_exposed_tools_mode(runtime.mcp, mode)
        exposed = {t.name for t in manager.list_tools()}
        if mode == "none+" + profile:
            assert exposed == set(profile.split(","))
        else:
            assert TOOL in exposed


@pytest.mark.asyncio
@pytest.mark.parametrize("url", [PUBLIC, PRIVATE])
async def test_real_telethon_sends_one_channel_request_for_the_exact_id(client, monkeypatch, url):
    class RecordingClient(TelegramClient):
        def __init__(self):
            super().__init__(StringSession(), 12345, "dummy_hash")
            self.calls = []

        async def __call__(self, request, **kwargs):
            self.calls.append(request)
            if isinstance(request, functions.contacts.ResolveUsernameRequest):
                return SimpleNamespace(
                    peer=types.PeerChannel(1001), users=[], chats=[client.entity]
                )
            if isinstance(request, functions.channels.GetChannelsRequest):
                return types.messages.Chats(chats=[client.entity])
            if isinstance(request, functions.channels.GetMessagesRequest):
                return types.messages.Messages(
                    messages=[post()], topics=[], chats=[client.entity], users=[]
                )
            pytest.fail(f"unexpected Telegram request: {type(request).__name__}")

    cl = RecordingClient()
    if url == PRIVATE:
        client.entity.username = None
        cl.session.process_entities([client.entity])
    monkeypatch.setattr(runtime, "clients", {"default": cl})
    assert "old post" in await messages.get_message_by_url(url)
    lookup, read = cl.calls
    if url == PUBLIC:
        assert lookup.username == "example_news"
    else:
        assert [peer.channel_id for peer in lookup.id] == [1001]
    assert read.channel.channel_id == 1001 and read.id == [42]

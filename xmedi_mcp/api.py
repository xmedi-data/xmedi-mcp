"""把一次工具调用对应到一次极媒 API 请求。"""

from __future__ import annotations

import json
from typing import Any

from xmedi_mcp.client import XmediClient, XmediError, compact, exactly_one
from xmedi_mcp.registry import BY_NAME

_client: XmediClient | None = None


def get_client() -> XmediClient:
    global _client
    if _client is None:
        _client = XmediClient()
    return _client


def reset_client(client: XmediClient | None = None) -> None:
    global _client
    if _client is not None:
        _client.close()
    _client = client


def as_tool_json(data: Any, meta: dict[str, Any]) -> str:
    return json.dumps({"ok": True, "data": data, "_meta": meta}, ensure_ascii=False)


def as_error_json(exc: XmediError) -> str:
    return json.dumps(
        {"ok": False, "error_code": exc.code, "message": exc.message, "_meta": exc.meta},
        ensure_ascii=False,
    )


def call(name: str, body: dict[str, Any] | None = None, *, client: XmediClient | None = None) -> str:
    spec = BY_NAME[name]
    c = client or get_client()
    try:
        data, meta = c.request(spec.method, spec.path, body)
    except XmediError as exc:
        return as_error_json(exc)
    return as_tool_json(data, meta)


def account_balance(*, client: XmediClient | None = None) -> str:
    return call("account_balance", client=client)


def wechat_search_articles(
    keyword: str,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
    publish_time_type: int | None = None,
    sort_type: int | None = None,
    *,
    client: XmediClient | None = None,
) -> str:
    if not keyword:
        return as_error_json(XmediError("VALIDATION_ERROR", "keyword 必填"))
    return call(
        "wechat_search_articles",
        compact(
            keyword=keyword,
            cursor=cursor,
            page=page,
            page_size=page_size,
            publish_time_type=publish_time_type,
            sort_type=sort_type,
        ),
        client=client,
    )


def wechat_article_detail(
    url: str | None = None,
    article_url: str | None = None,
    article_id: str | None = None,
    *,
    client: XmediClient | None = None,
) -> str:
    return _one(
        "wechat_article_detail",
        "url、article_url、article_id 只能填一个。已有文章链接时不要先搜索。",
        client,
        url=url,
        article_url=article_url,
        article_id=article_id,
    )


def wechat_article_html(
    url: str | None = None,
    article_url: str | None = None,
    article_id: str | None = None,
    *,
    client: XmediClient | None = None,
) -> str:
    return _one(
        "wechat_article_html",
        "url、article_url、article_id 只能填一个。只要排版时才调，不要和详情连着打同一条。",
        client,
        url=url,
        article_url=article_url,
        article_id=article_id,
    )


def douyin_search_videos(
    keyword: str,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
    publish_time_type: int | None = None,
    sort_type: int | None = None,
    *,
    client: XmediClient | None = None,
) -> str:
    if not keyword:
        return as_error_json(XmediError("VALIDATION_ERROR", "keyword 必填"))
    return call(
        "douyin_search_videos",
        compact(
            keyword=keyword,
            cursor=cursor,
            page=page,
            page_size=page_size,
            publish_time_type=publish_time_type,
            sort_type=sort_type,
        ),
        client=client,
    )


def xhs_search_notes(
    keyword: str,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
    *,
    client: XmediClient | None = None,
) -> str:
    if not keyword:
        return as_error_json(XmediError("VALIDATION_ERROR", "keyword 必填"))
    return call(
        "xhs_search_notes",
        compact(keyword=keyword, cursor=cursor, page=page, page_size=page_size),
        client=client,
    )


def douyin_video_detail(
    aweme_id: str | None = None,
    url: str | None = None,
    share_text: str | None = None,
    *,
    client: XmediClient | None = None,
) -> str:
    return _one(
        "douyin_video_detail",
        "aweme_id、url、share_text 只能填一个。短链可直接放在 url 或 share_text。",
        client,
        aweme_id=aweme_id,
        url=url,
        share_text=share_text,
    )


def xhs_note_detail(
    note_id: str | None = None,
    url: str | None = None,
    share_text: str | None = None,
    *,
    client: XmediClient | None = None,
) -> str:
    return _one(
        "xhs_note_detail",
        "note_id、url、share_text 只能填一个。短链可直接放在 share_text。",
        client,
        note_id=note_id,
        url=url,
        share_text=share_text,
    )


def douyin_user_posts(
    sec_user_id: str | None = None,
    share_url: str | None = None,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
    *,
    client: XmediClient | None = None,
) -> str:
    return _one(
        "douyin_user_posts",
        "sec_user_id 与 share_url 只能填一个。不要用昵称猜测账号。",
        client,
        extra=compact(cursor=cursor, page=page, page_size=page_size),
        sec_user_id=sec_user_id,
        share_url=share_url,
    )


def xhs_user_notes(
    user_id: str | None = None,
    share_url: str | None = None,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
    *,
    client: XmediClient | None = None,
) -> str:
    return _one(
        "xhs_user_notes",
        "user_id 与 share_url 只能填一个。不要用昵称猜测账号。",
        client,
        extra=compact(cursor=cursor, page=page, page_size=page_size),
        user_id=user_id,
        share_url=share_url,
    )


def wechat_account_posts(
    account_id: str | None = None,
    gh_id: str | None = None,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
    *,
    client: XmediClient | None = None,
) -> str:
    try:
        body = exactly_one(
            "account_id 与 gh_id 只能填一个，都是 gh_ 开头的原始 ID。不要按公众号名称猜测。",
            account_id=account_id,
            gh_id=gh_id,
        )
    except XmediError as exc:
        return as_error_json(exc)
    ident = next(iter(body.values()))
    if not str(ident).startswith("gh_"):
        return as_error_json(XmediError("VALIDATION_ERROR", "只接受 gh_ 开头的原始 ID。没有原始 ID 时停下来问用户，不要按名称猜测。"))
    body.update(compact(cursor=cursor, page=page, page_size=page_size))
    return call("wechat_account_posts", body, client=client)


def douyin_resolve_id(
    share_text: str | None = None,
    share_url: str | None = None,
    url: str | None = None,
    *,
    client: XmediClient | None = None,
) -> str:
    return _one(
        "douyin_resolve_id",
        "share_text、share_url、url 只能填一个。",
        client,
        share_text=share_text,
        share_url=share_url,
        url=url,
    )


def douyin_video_comments(
    aweme_id: str | None = None,
    url: str | None = None,
    share_text: str | None = None,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
    *,
    client: XmediClient | None = None,
) -> str:
    return _one(
        "douyin_video_comments",
        "aweme_id、url、share_text 只能填一个。v.douyin.com 短链要先用 douyin_resolve_id。",
        client,
        extra=compact(cursor=cursor, page=page, page_size=page_size),
        aweme_id=aweme_id,
        url=url,
        share_text=share_text,
    )


def xhs_resolve_id(
    share_text: str | None = None,
    share_url: str | None = None,
    url: str | None = None,
    *,
    client: XmediClient | None = None,
) -> str:
    return _one(
        "xhs_resolve_id",
        "share_text、share_url、url 只能填一个。",
        client,
        share_text=share_text,
        share_url=share_url,
        url=url,
    )


def xhs_note_comments(
    note_id: str | None = None,
    url: str | None = None,
    share_text: str | None = None,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
    *,
    client: XmediClient | None = None,
) -> str:
    return _one(
        "xhs_note_comments",
        "note_id、url、share_text 只能填一个。",
        client,
        extra=compact(cursor=cursor, page=page, page_size=page_size),
        note_id=note_id,
        url=url,
        share_text=share_text,
    )


def channels_search_accounts(
    keyword: str,
    page: int | None = None,
    page_size: int | None = None,
    *,
    client: XmediClient | None = None,
) -> str:
    if not keyword:
        return as_error_json(XmediError("VALIDATION_ERROR", "keyword 必填"))
    return call(
        "channels_search_accounts",
        compact(keyword=keyword, page=page, page_size=page_size),
        client=client,
    )


def channels_resolve_account(
    url: str | None = None,
    username: str | None = None,
    *,
    client: XmediClient | None = None,
) -> str:
    return _one(
        "channels_resolve_account",
        "url（分享短链）与 username（sph 短号）只能填一个。昵称不能用来解析，要按昵称找号请用 channels_search_accounts。",
        client,
        url=url,
        username=username,
    )


def channels_profile(
    channel_id: str,
    *,
    client: XmediClient | None = None,
) -> str:
    if not channel_id:
        return as_error_json(XmediError("VALIDATION_ERROR", "channel_id 必填，形如 v2_…@finder"))
    return call("channels_profile", compact(channel_id=channel_id), client=client)


def channels_feeds_list(
    channel_id: str,
    cursor: str | None = None,
    *,
    client: XmediClient | None = None,
) -> str:
    if not channel_id:
        return as_error_json(XmediError("VALIDATION_ERROR", "channel_id 必填，形如 v2_…@finder"))
    return call("channels_feeds_list", compact(channel_id=channel_id, cursor=cursor), client=client)


def channels_feeds_search(
    channel_id: str,
    keyword: str,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
    *,
    client: XmediClient | None = None,
) -> str:
    if not channel_id:
        return as_error_json(XmediError("VALIDATION_ERROR", "channel_id 必填，形如 v2_…@finder"))
    if not keyword:
        return as_error_json(XmediError("VALIDATION_ERROR", "keyword 必填"))
    return call(
        "channels_feeds_search",
        compact(channel_id=channel_id, keyword=keyword, cursor=cursor, page=page, page_size=page_size),
        client=client,
    )


def channels_convert_id(
    export_id: str,
    *,
    client: XmediClient | None = None,
) -> str:
    if not export_id:
        return as_error_json(XmediError("VALIDATION_ERROR", "export_id 必填，形如 export/ 开头。反向转换不支持。"))
    return call("channels_convert_id", compact(export_id=export_id), client=client)


def channels_feed_metrics(
    feed_id: str,
    *,
    client: XmediClient | None = None,
) -> str:
    if not feed_id:
        return as_error_json(XmediError("VALIDATION_ERROR", "feed_id 必填。export_id 先用 channels_convert_id 转换。"))
    return call("channels_feed_metrics", compact(feed_id=feed_id), client=client)


def channels_resolve_feed(
    url: str,
    *,
    client: XmediClient | None = None,
) -> str:
    if not url:
        return as_error_json(XmediError("VALIDATION_ERROR", "url 必填，传视频号分享短链。已经有 feed_id 时不要调用。"))
    return call("channels_resolve_feed", compact(url=url), client=client)


def channels_feed_comments(
    feed_id: str,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
    *,
    client: XmediClient | None = None,
) -> str:
    if not feed_id:
        return as_error_json(XmediError("VALIDATION_ERROR", "feed_id 必填。export_id 先用 channels_convert_id 转换。"))
    return call(
        "channels_feed_comments",
        compact(feed_id=feed_id, cursor=cursor, page=page, page_size=page_size),
        client=client,
    )


def _one(
    name: str,
    message: str,
    client: XmediClient | None,
    extra: dict[str, Any] | None = None,
    **fields: Any,
) -> str:
    try:
        body = exactly_one(message, **fields)
    except XmediError as exc:
        return as_error_json(exc)
    if extra:
        body.update(extra)
    return call(name, body, client=client)

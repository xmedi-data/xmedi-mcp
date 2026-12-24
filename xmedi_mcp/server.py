"""极媒数据 MCP。每个工具对应一次按次计费的 API 调用。"""

from __future__ import annotations

from xmedi_mcp import api
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    "xmedi",
    instructions=(
        "极媒数据（Xmedi Data）提供新媒体原始数据。"
        "用顾客自己的 XMEDI_API_KEY 调用。"
        "每次响应的 _meta.cost_fen 是本次扣费（分），_meta.balance_fen 是余额（分）。"
        "ok 为 false、余额不足或这一步失败时停止，不要改调另一个工具重试。"
        "翻页把上一轮 data.next_cursor 原样放进 cursor，用户没有要求下一页时不要继续翻。"
        "只返回原始字段，不要代写标题、舆情结论或报告。"
    ),
)


@mcp.tool()
def account_balance() -> str:
    """查询 API 账户余额。不扣费。余额单位是分。"""
    return api.account_balance()


@mcp.tool()
def wechat_search_articles(
    keyword: str,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
    publish_time_type: int | None = None,
    sort_type: int | None = None,
) -> str:
    """按关键词搜索微信公众号文章。publish_time_type：0 不限，1 一天，2 七天，3 半年。sort_type：0 相关性，1 最新，2 最热。下一页回传 data.next_cursor。"""
    return api.wechat_search_articles(
        keyword,
        cursor=cursor,
        page=page,
        page_size=page_size,
        publish_time_type=publish_time_type,
        sort_type=sort_type,
    )


@mcp.tool()
def wechat_article_detail(
    url: str | None = None,
    article_url: str | None = None,
    article_id: str | None = None,
) -> str:
    """根据公众号文章链接取出纯文本正文。url、article_url、article_id 只能填一个。已有链接时不要先搜索。失败不要改关键词再搜。不要和 wechat_article_html 连着打同一条。"""
    return api.wechat_article_detail(url=url, article_url=article_url, article_id=article_id)


@mcp.tool()
def wechat_article_html(
    url: str | None = None,
    article_url: str | None = None,
    article_id: str | None = None,
) -> str:
    """根据公众号文章链接取出带排版的正文 HTML。url、article_url、article_id 只能填一个。只要排版或图片时才调。默认正文走 wechat_article_detail，不要和详情连着打同一条。"""
    return api.wechat_article_html(url=url, article_url=article_url, article_id=article_id)


@mcp.tool()
def douyin_search_videos(
    keyword: str,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
    publish_time_type: int | None = None,
    sort_type: int | None = None,
) -> str:
    """按关键词搜索抖音视频。publish_time_type：0 不限，1 一天，7 一周，180 半年。sort_type：0 综合，1 最多点赞，2 最新。下一页回传 data.next_cursor。结果不含互动数。"""
    return api.douyin_search_videos(
        keyword,
        cursor=cursor,
        page=page,
        page_size=page_size,
        publish_time_type=publish_time_type,
        sort_type=sort_type,
    )


@mcp.tool()
def xhs_search_notes(
    keyword: str,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
) -> str:
    """按关键词搜索小红书笔记。下一页回传 data.next_cursor。结果不含点赞和评论数。"""
    return api.xhs_search_notes(keyword, cursor=cursor, page=page, page_size=page_size)


@mcp.tool()
def douyin_video_detail(
    aweme_id: str | None = None,
    url: str | None = None,
    share_text: str | None = None,
) -> str:
    """查询一条抖音视频的详情和互动数。aweme_id、url、share_text 只能填一个。短链可以直接传。不要和搜索连着为同一条再打一次。"""
    return api.douyin_video_detail(aweme_id=aweme_id, url=url, share_text=share_text)


@mcp.tool()
def xhs_note_detail(
    note_id: str | None = None,
    url: str | None = None,
    share_text: str | None = None,
) -> str:
    """查询一篇小红书笔记的详情和互动数。note_id、url、share_text 只能填一个。短链放在 share_text。"""
    return api.xhs_note_detail(note_id=note_id, url=url, share_text=share_text)


@mcp.tool()
def douyin_user_posts(
    sec_user_id: str | None = None,
    share_url: str | None = None,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
) -> str:
    """拉取一个抖音账号的作品。sec_user_id 与主页 share_url 只能填一个。没有主页链接时停下来问用户，不要按昵称搜索。"""
    return api.douyin_user_posts(
        sec_user_id=sec_user_id,
        share_url=share_url,
        cursor=cursor,
        page=page,
        page_size=page_size,
    )


@mcp.tool()
def xhs_user_notes(
    user_id: str | None = None,
    share_url: str | None = None,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
) -> str:
    """拉取一个小红书账号的笔记。user_id 与主页 share_url 只能填一个。没有主页链接时停下来问用户。"""
    return api.xhs_user_notes(
        user_id=user_id,
        share_url=share_url,
        cursor=cursor,
        page=page,
        page_size=page_size,
    )


@mcp.tool()
def wechat_account_posts(
    account_id: str | None = None,
    gh_id: str | None = None,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
) -> str:
    """拉取指定公众号的历史发文。account_id 与 gh_id 只能填一个，都是 gh_ 开头的原始 ID。没有原始 ID 时停下来问用户，不要按名称猜测。下一页回传 data.next_cursor。接口可能要等数十秒。"""
    return api.wechat_account_posts(
        account_id=account_id,
        gh_id=gh_id,
        cursor=cursor,
        page=page,
        page_size=page_size,
    )


@mcp.tool()
def douyin_resolve_id(
    share_text: str | None = None,
    share_url: str | None = None,
    url: str | None = None,
) -> str:
    """把抖音分享文案或短链解析成作品 ID 和长链。三个参数只能填一个。已经有纯数字作品 ID 时不要调用。"""
    return api.douyin_resolve_id(share_text=share_text, share_url=share_url, url=url)


@mcp.tool()
def douyin_video_comments(
    aweme_id: str | None = None,
    url: str | None = None,
    share_text: str | None = None,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
) -> str:
    """拉取一条抖音视频的一级评论。不接受 v.douyin.com 短链，短链先用 douyin_resolve_id。下一页回传 data.next_cursor。"""
    return api.douyin_video_comments(
        aweme_id=aweme_id,
        url=url,
        share_text=share_text,
        cursor=cursor,
        page=page,
        page_size=page_size,
    )


@mcp.tool()
def xhs_resolve_id(
    share_text: str | None = None,
    share_url: str | None = None,
    url: str | None = None,
) -> str:
    """把小红书分享文案或短链解析成笔记 ID 和长链。三个参数只能填一个。已经有笔记 ID 时不要调用。"""
    return api.xhs_resolve_id(share_text=share_text, share_url=share_url, url=url)


@mcp.tool()
def xhs_note_comments(
    note_id: str | None = None,
    url: str | None = None,
    share_text: str | None = None,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
) -> str:
    """拉取一篇小红书笔记的一级评论。note_id、url、share_text 只能填一个。下一页回传 data.next_cursor。"""
    return api.xhs_note_comments(
        note_id=note_id,
        url=url,
        share_text=share_text,
        cursor=cursor,
        page=page,
        page_size=page_size,
    )


@mcp.tool()
def channels_search_accounts(
    keyword: str,
    page: int | None = None,
    page_size: int | None = None,
) -> str:
    """按关键词搜索视频号账号，返回候选号和 channel_id。页码翻页（page 从 1 起），不是游标。找到候选后按昵称确认是哪一个，再取 channel_id 用。"""
    return api.channels_search_accounts(keyword, page=page, page_size=page_size)


@mcp.tool()
def channels_resolve_account(
    url: str | None = None,
    username: str | None = None,
) -> str:
    """把视频号分享短链或 sph 短号解析成 channel_id。url 与 username 只能填一个。昵称不能用来解析——只有昵称时用 channels_search_accounts 搜候选。"""
    return api.channels_resolve_account(url=url, username=username)


@mcp.tool()
def channels_profile(
    channel_id: str,
) -> str:
    """查询视频号账号资料和粉丝数。channel_id 形如 v2_…@finder。"""
    return api.channels_profile(channel_id)


@mcp.tool()
def channels_feeds_list(
    channel_id: str,
    cursor: str | None = None,
) -> str:
    """拉取一个视频号的作品列表。channel_id 形如 v2_…@finder。没有 channel_id 时停下来问用户，不要按昵称猜测。下一页回传 data.next_cursor。列表不含互动数。"""
    return api.channels_feeds_list(channel_id, cursor=cursor)


@mcp.tool()
def channels_feeds_search(
    channel_id: str,
    keyword: str,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
) -> str:
    """在一个视频号内按关键词搜作品。返回的是 export/ 开头、会过期的 export_id，不是 feed_id；评论和互动接口要的 feed_id 用 channels_convert_id 换。"""
    return api.channels_feeds_search(channel_id, keyword, cursor=cursor, page=page, page_size=page_size)


@mcp.tool()
def channels_convert_id(
    export_id: str,
) -> str:
    """把号内搜索返回的 export_id 换成作品 feed_id（返回里的 object_id）。反向转换不支持。已经是 feed_id 时不要调用。"""
    return api.channels_convert_id(export_id)


@mcp.tool()
def channels_feed_metrics(
    feed_id: str,
) -> str:
    """查询一条视频号作品的阅读、点赞等互动数据。feed_id 超过 JS 安全整数，按字符串原样保存和传递，不要转成数字。"""
    return api.channels_feed_metrics(feed_id)


@mcp.tool()
def channels_resolve_feed(
    url: str,
) -> str:
    """把视频号作品分享短链解析成作品信息。已经有 feed_id 时不要调用。"""
    return api.channels_resolve_feed(url)


@mcp.tool()
def channels_feed_comments(
    feed_id: str,
    cursor: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
) -> str:
    """拉取一条视频号作品的一级评论。只接 feed_id；手里是 export_id 时先用 channels_convert_id 换，是分享短链时先用 channels_resolve_feed。下一页回传 data.next_cursor。"""
    return api.channels_feed_comments(feed_id, cursor=cursor, page=page, page_size=page_size)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()

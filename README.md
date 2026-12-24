# 极媒数据 MCP

mcp-name: io.github.xmedi-data/xmedi-mcp

用顾客自己的 API Key，在本机把极媒数据接到 Cursor、Claude Desktop 或 Codex。每个工具对应一次 API 调用，每次响应都带 `_meta.request_id`，出问题可凭它追溯定位。

官网说明：https://www.xmedi.cn/mcp?utm_source=pypi

MCP 没有的接口，用同一把 Key 直接调 REST：https://www.xmedi.cn/docs?utm_source=pypi

## 安装

```bash
pip install xmedi-mcp
```

PyPI 页面：https://pypi.org/project/xmedi-mcp/ 。也可以从 GitHub 源码安装：`pip install "xmedi-mcp @ git+https://github.com/xmedi-data/xmedi-mcp.git"`。

## 配置

在 https://www.xmedi.cn/agent?utm_source=pypi 注册并创建 API Key。人也可以走网页注册。Cursor 的 MCP 配置：

```json
{
  "mcpServers": {
    "xmedi": {
      "command": "xmedi-mcp",
      "env": {
        "XMEDI_API_KEY": "xm_live_..."
      }
    }
  }
}
```

Claude Desktop 使用同一条命令，写进 `claude_desktop_config.json` 的 `mcpServers`。

Codex：

```bash
codex mcp add xmedi --env XMEDI_API_KEY=xm_live_... -- xmedi-mcp
```

或写入 `~/.codex/config.toml`：

```toml
[mcp_servers.xmedi]
command = "xmedi-mcp"
env = { XMEDI_API_KEY = "xm_live_..." }
tool_timeout_sec = 120
```

Key 放环境变量，不要写进仓库。部分数据接口要等待数十秒，可把 `tool_timeout_sec` 调到与等待时间匹配。可选环境变量 `XMEDI_BASE_URL`，默认 `https://api.xmedi.cn/api/v1`。

## 工具

| 工具 | 接口 |
| --- | --- |
| `account_balance` | 余额，不扣费 |
| `wechat_search_articles` | 公众号文章搜索 |
| `wechat_article_detail` | 公众号文章详情 |
| `wechat_article_html` | 公众号文章正文 HTML |
| `douyin_search_videos` | 抖音视频搜索 |
| `xhs_search_notes` | 小红书笔记搜索 |
| `douyin_video_detail` | 抖音视频详情 |
| `xhs_note_detail` | 小红书笔记详情 |
| `douyin_user_posts` | 抖音账号作品 |
| `xhs_user_notes` | 小红书账号笔记 |
| `wechat_account_posts` | 公众号历史发文 |
| `douyin_resolve_id` | 抖音链接解析 |
| `douyin_video_comments` | 抖音一级评论 |
| `xhs_resolve_id` | 小红书链接解析 |
| `xhs_note_comments` | 小红书一级评论 |
| `channels_search_accounts` | 视频号搜号 |
| `channels_feeds_search` | 视频号号内搜索 |
| `channels_convert_id` | 视频号 export_id 换 feed_id |
| `channels_feed_metrics` | 视频号作品互动数 |
| `channels_resolve_account` | 视频号账号解析 |
| `channels_profile` | 视频号账号资料 |
| `channels_feeds_list` | 视频号作品列表 |
| `channels_resolve_feed` | 视频号作品短链解析 |
| `channels_feed_comments` | 视频号一级评论 |

`ok` 为 false，或 `error_code` 为 `INSUFFICIENT_BALANCE` 时停止。翻页只回传上一轮的 `data.next_cursor`。抖音视频搜索的旧纯数字游标已失效，从第一页重取。用户没有要求下一页时不要继续翻。

技能说明：https://github.com/xmedi-data/xmedi-skills

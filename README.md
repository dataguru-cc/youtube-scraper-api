# YouTube Scraper API

Scrape YouTube with a JSON API. This repo has working Python examples for DataGuru's YouTube scraper APIs: YouTube Channel Details, YouTube Video Comments and YouTube Video Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## YouTube APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [YouTube Channel Details](#youtube-channel-details) | Scrape YouTube channel metadata, subscriber count, total video count, description, and links. | $0.0022 | [https://dataguru.cc/apis/youtube-channel/](https://dataguru.cc/apis/youtube-channel/) |
| [YouTube Video Comments](#youtube-video-comments) | Extract top comments, author usernames, upvote counts, and replies from a YouTube video. | $0.0012 | [https://dataguru.cc/apis/youtube-comments/](https://dataguru.cc/apis/youtube-comments/) |
| [YouTube Video Details](#youtube-video-details) | Extract YouTube video details, views, likes, publication date, description, and tags. | $0.0022 | [https://dataguru.cc/apis/youtube-video/](https://dataguru.cc/apis/youtube-video/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/youtube-scraper-api.git
cd youtube-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py youtube-channel
```

## Examples

Every example covers all 3 YouTube APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O youtube.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### YouTube Channel Details

Scrape YouTube channel metadata, subscriber count, total video count, description, and links.

- Endpoint: `POST https://api.dataguru.cc/api/v1/youtube/channel`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/youtube-channel/
- Documentation: https://dataguru.cc/documentation/youtube-channel/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | YouTube channel URL or @handle |

**Response fields:** `about`, `channel`, `highlighted_video`, `videos_sections`, `shorts_sections`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/youtube/channel" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "@MrBeast"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "about": {
    "description": "string",
    "subscribers": "string",
    "subscribers_extracted": 0,
    "videos": "string",
    "views": "string",
    "joined_date_text": "string",
    "joined_date": "2026-01-01T12:00:00Z",
    "links": [
      "string"
    ]
  },
  "channel": {
    "handle": "string",
    "id": "1234567890",
    "title": "string",
    "subscribers": "string",
    "videos": "string",
    "description": "string",
    "keywords": "string",
    "available_countries": [
      "string"
    ],
    "tags": [
      "string"
    ],
    "facebook_profile_id": "1234567890",
    "first_link": "https://example.com/...",
    "is_family_safe": false,
    "avatar": "string",
    "banner": "string"
  },
  "highlighted_video": {
    "id": "1234567890",
    "title": "string",
    "link": "https://example.com/...",
    "description": "string",
    "external_links": [
      "string"
    ],
    "views": "string",
    "published_time": "string"
  },
  "videos_sections": [
    {
      "section_title": "string",
      "videos": [
        "string"
      ]
    }
  ],
  "shorts_sections": [
    {
      "section_title": "string",
      "videos": [
        "string"
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "YouTube Channel Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### YouTube Video Comments

Extract top comments, author usernames, upvote counts, and replies from a YouTube video.

- Endpoint: `POST https://api.dataguru.cc/api/v1/youtube/comments`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/youtube-comments/
- Documentation: https://dataguru.cc/documentation/youtube-comments/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Number of comments to return Default: `20`. |
| `video_url` | string | yes | YouTube video URL |

**Response fields:** `comment_id`, `link`, `channel`, `published_date`, `text`, `likes`, `replies`, `replies_next_page_token`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/youtube/comments" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ", "limit": 10}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "comments": [
    {
      "comment_id": "1234567890",
      "link": "https://example.com/...",
      "channel": {
        "id": "1234567890",
        "handle": "string",
        "link": "https://example.com/...",
        "thumbnail": "string"
      },
      "published_date": "2026-01-01T12:00:00Z",
      "text": "string",
      "likes": "string",
      "replies": "string",
      "replies_next_page_token": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "YouTube Video Comments",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### YouTube Video Details

Extract YouTube video details, views, likes, publication date, description, and tags.

- Endpoint: `POST https://api.dataguru.cc/api/v1/youtube/video`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/youtube-video/
- Documentation: https://dataguru.cc/documentation/youtube-video/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | YouTube video URL or video ID |

**Response fields:** `video_id`, `title`, `description`, `channel_id`, `channel_title`, `publish_date`, `category`, `duration_seconds`, `high_res_thumbnail_urls`, `tags_keywords`, `view_count`, `like_count`, `comment_count`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/youtube/video" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "video_metadata": {
    "video_id": "1234567890",
    "title": "string",
    "description": "string",
    "channel_id": "1234567890",
    "channel_title": "string",
    "publish_date": "2026-01-01T12:00:00Z",
    "category": "string",
    "duration_seconds": 0,
    "high_res_thumbnail_urls": [
      "https://example.com/..."
    ],
    "tags_keywords": [
      "string"
    ],
    "view_count": 0,
    "like_count": 0,
    "comment_count": 0
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "YouTube Video Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).

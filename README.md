# YouTube Scraper API

Scrape YouTube with a JSON API. This repo has working Python examples for DataGuru's YouTube scraper APIs: YouTube Channel Details, YouTube Video Comments and YouTube Video Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## YouTube APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [YouTube Channel Details](#youtube-channel-details) | Scrape YouTube channel metadata, subscriber count, total video count, description, and links. | $0.0012 | [https://dataguru.cc/apis/youtube-channel/](https://dataguru.cc/apis/youtube-channel/) |
| [YouTube Video Comments](#youtube-video-comments) | Extract top comments, author usernames, upvote counts, and replies from a YouTube video. | $0.0012 | [https://dataguru.cc/apis/youtube-comments/](https://dataguru.cc/apis/youtube-comments/) |
| [YouTube Video Details](#youtube-video-details) | Extract YouTube video details, views, likes, publication date, description, and tags. | $0.0012 | [https://dataguru.cc/apis/youtube-video/](https://dataguru.cc/apis/youtube-video/) |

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
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 100 requests/minute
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
    "description": "SUBSCRIBE FOR A COOKIE! New MrBeast or MrBeast Gaming video every single Saturday at noon eastern time! Accomplishments: - Raised $20,000,000 To Plant 20,000,000 Trees - Removed 30,000,000 pounds of trash from the ocean - Helped 2,000 people walk again - Helped 1,000 blind people see - Helped 1,000 deaf people hear - Built wells in Africa - Built and gave away 100 houses - Adopted every dog in a…",
    "subscribers": "530M subscribers",
    "subscribers_extracted": 530000000,
    "videos": "1,021 videos",
    "views": "150,233,482,318 views",
    "joined_date_text": "Joined Feb 19, 2012",
    "joined_date": "2012-02-19",
    "links": [
      "https://www.instagram.com/mrbeast/",
      "https://twitter.com/MrBeast",
      "https://facebook.com/mrbeast/"
    ]
  },
  "channel": {
    "handle": "http://www.youtube.com/@MrBeast",
    "id": "UCX6OQ3DkcsbYNE6H8uQQuVA",
    "title": "MrBeast",
    "subscribers": "530M subscribers",
    "videos": "1,021 videos",
    "description": "SUBSCRIBE FOR A COOKIE! New MrBeast or MrBeast Gaming video every single Saturday at noon eastern time! Accomplishments: - Raised $20,000,000 To Plant 20,000,000 Trees - Removed 30,000,000 pounds of trash from the ocean - Helped 2,000 people walk again - Helped 1,000 blind people see - Helped 1,000 deaf people hear - Built wells in Africa - Built and gave away 100 houses - Adopted every dog in a…",
    "keywords": "mrbeast6000 beast mrbeast Mr.Beast mr",
    "available_countries": [
      "BM",
      "CA",
      "RE",
      "BT",
      "MA"
    ],
    "tags": [],
    "facebook_profile_id": "mrbeast",
    "first_link": "https://www.instagram.com/mrbeast/",
    "is_family_safe": true,
    "avatar": "https://yt3.googleusercontent.com/nxYrc_1_2f77DoBadyxMTmv7ZpRZapHR5jbuYe7PlPd5cIRJxtNNEYyOC0ZsxaDyJJzXrnJiuDE=s900-c-k-c0x00ffffff-no-rj",
    "banner": "https://yt3.googleusercontent.com/mHMO_eEMp0dPvh0ADwXhPXNYb_GnjSVsLI8biqF1CpxT8OPl7izhNQsDPD3JHhd5y5Mg9GrP=w2560-fcrop64=1,00005a57ffffa5a8-k-c0xffffffff-no-nd-rj"
  },
  "highlighted_video": {
    "id": "6C-xmYnZ_Rc",
    "title": "Drive Around Earth In Lamborghini, Keep It!",
    "link": "https://www.youtube.com/watch?v=6C-xmYnZ_Rc",
    "description": "Want a chance to win this Lambo? Download Whatnot, follow me so you get notified when the 100 car giveaway stream starts. We’re streaming live at 11/29 at 2 PM ET and when we hit 1M viewers we’re giving away the Lambo. So tell your friends and family to join too! ",
    "external_links": [
      "https://www.youtube.com/redirect?event=video_description&redir_token=QVBBeU1haWY4MkczdUk0ZVJBNVA4Umc3bXhZb3xBTnNnTVlUV0I1a1EtNktrOEY3ZGxsNXd2WDJKWHlfUTZyYWpzSml1MU5GN2otZy1Qd2owNWZ2SU1jLTQxUExuN0pQS3hxMHg1eFRCV081RmwtZXhicWxCcVBRNjFaZDlrN1Mt&q=https%3A%2F%2Fwhatnot.com%2Finvite%2Fmrbeast",
      "https://www.youtube.com/redirect?event=video_description&redir_token=QVBBeU1haE43cHhrYzNWME5qa0pQX3RfT2VtUHxBTnNnTVlSdkRCZkFPNDItS2Y2YzhwZVB2VmVJYVZOd2g1WjJpY1BZTi1rNktuTUNYMF9memJtYWp5YkpGdzR6NENvdFJtS3pJSFRSSkJOc1RPNUxkaWZQbXp0QXJfMkNfQzNs&q=https%3A%2F%2Fstarbucks.app.link%2FMrBeast",
      "https://www.youtube.com/redirect?event=video_description&redir_token=QVBBeU1hakZkSm1FUTFRcDVwWmpJNU5ZWUR2U3xBTnNnTVlTTW14WGw1Yy1NQ2hyV2FoSXo5ZTI0bXdUTlBxVGpEZTNDb1NjcTlUZDQ2UzRjUmlLWG1MZU4tVlBzdllvTTF0UlR2ckJPYmxUQ1g0TW9uNnk1eU9aemY3aUtRaVFr&q=https%3A%2F%2Fwww.walmart.com%2Fbrowse%2F0%3Ffacet%3Dbrand%253AMrBeast%2BLab%26sort%3Dnew",
      "https://www.youtube.com/redirect?event=video_description&redir_token=QVBBeU1hZ0cyUWJ1djJMckRMS1I2WTBnZXJBVnxBTnNnTVlTZzFYQk01N0daNVNOaUVZZE5XelpSSlVXN2FPQWJHY0V4T0d0Snc3LXJid19IVi1yS2ZxLTFDbFNKQlR2SzNtOVdCeVNQN3VlVUd0SEp3TTkwdDhDZTJzOG80QVFl&q=https%3A%2F%2Fwww.target.com%2Fb%2Fmrbeast-lab%2F-%2FN-q643leplfr8",
      "https://www.youtube.com/redirect?event=video_description&redir_token=QVBBeU1hZ09yaGlYSmdWdWNORy1LTkFoc2g0YXxBTnNnTVlTMjMtMk9jbURQaDdjV2Rsd1JncFZGY1VTNlkwUWdsVHVsdzBJaHY3Y3BaeUhJcnliN0VyMjhjZ1IxUzRlZEZDVFlPQ1N4eTRkY1RSOTUwTV9oeXkyMXRaU2Qyc0to&q=https%3A%2F%2Fwww.amazon.com%2Fstores%2FMrBeastLab%2Fpage%2F014CEE25-218D-402D-9147-023CB9E503D6"
    ],
    "views": "142778468",
    "published_time": "2w ago"
  },
  "videos_sections": [
    {
      "section_title": "New Uploads",
      "videos": []
    },
    {
      "section_title": "Popular videos",
      "videos": []
    },
    {
      "section_title": "Sub To All Channels For Cookie",
      "videos": []
    }
  ],
  "shorts_sections": [],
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
- Rate limit: 100 requests/minute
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
      "comment_id": "UgwW_cL1iucaVqoLCZV4AaABAg",
      "link": "https://www.youtube.com/watch?v=dQw4w9WgXcQ&lc=UgwW_cL1iucaVqoLCZV4AaABAg",
      "channel": {
        "id": "UCoy2vOg3H7b3xBJ4ApgqiNw",
        "handle": "@cal3819",
        "link": "https://www.youtube.com/@cal3819",
        "thumbnail": "https://yt3.ggpht.com/N2fVkwHDXMh3cTFmTROnSKyVKlofY3SDaX74aWglH4Kp7FKJKs3_qCF86EG3yMFB0mm2pyCZvQ=s88-c-k-c0x00ffffff-no-rj"
      },
      "published_date": "7 years ago",
      "text": "When they put ads so you can't rickroll anymore",
      "likes": "130K",
      "replies": "710",
      "replies_next_page_token": "Eg0SC2RRdzR3OVdnWGNRGAYygwEaUBIaVWd3V19jTDFpdWNhVnFvTENaVjRBYUFCQWciAggAKhhVQ3VBWEZrZ3N3MUw3eGFDZm5kNUpKT3cyC2RRdzR3OVdnWGNRQAFICoIBAggBQi9jb21tZW50LXJlcGxpZXMtaXRlbS1VZ3dXX2NMMWl1Y2FWcW9MQ1pWNEFhQUJBZw%3D%3D"
    },
    {
      "comment_id": "UgwPwTibxdgqCHZxktd4AaABAg",
      "link": "https://www.youtube.com/watch?v=dQw4w9WgXcQ&lc=UgwPwTibxdgqCHZxktd4AaABAg",
      "channel": {
        "id": "UCdi6tGxvFvTRGe-7dAn7m7w",
        "handle": "@bdr8823",
        "link": "https://www.youtube.com/@bdr8823",
        "thumbnail": "https://yt3.ggpht.com/ytc/AIdro_kcDoQJUNDkDzTrA5kaF5ADVujN-6UcDjMP2Kydtw=s88-c-k-c0x00ffffff-no-rj"
      },
      "published_date": "7 years ago",
      "text": "My algebra teacher said that this was a link to the test answers",
      "likes": "76K",
      "replies": "775",
      "replies_next_page_token": "Eg0SC2RRdzR3OVdnWGNRGAYygwEaUBIaVWd3UHdUaWJ4ZGdxQ0haeGt0ZDRBYUFCQWciAggAKhhVQ3VBWEZrZ3N3MUw3eGFDZm5kNUpKT3cyC2RRdzR3OVdnWGNRQAFICoIBAggBQi9jb21tZW50LXJlcGxpZXMtaXRlbS1VZ3dQd1RpYnhkZ3FDSFp4a3RkNEFhQUJBZw%3D%3D"
    },
    {
      "comment_id": "UgyyEqaBXOKgoi4cf7l4AaABAg",
      "link": "https://www.youtube.com/watch?v=dQw4w9WgXcQ&lc=UgyyEqaBXOKgoi4cf7l4AaABAg",
      "channel": {
        "id": "UCNRtoaGfHCLksAz2ofEAfgA",
        "handle": "@JetpackGamer456",
        "link": "https://www.youtube.com/@JetpackGamer456",
        "thumbnail": "https://yt3.ggpht.com/ytc/AIdro_nyhrpC59MDbvwlTlkeHmG6xvzXfJQdI4SBR7r8a5XLhJg=s88-c-k-c0x00ffffff-no-rj"
      },
      "published_date": "7 years ago (edited)",
      "text": "Ok let’s be honest here\nRick rolling is the one meme that will never die",
      "likes": "432K",
      "replies": "836",
      "replies_next_page_token": "Eg0SC2RRdzR3OVdnWGNRGAYygwEaUBIaVWd5eUVxYUJYT0tnb2k0Y2Y3bDRBYUFCQWciAggAKhhVQ3VBWEZrZ3N3MUw3eGFDZm5kNUpKT3cyC2RRdzR3OVdnWGNRQAFICoIBAggBQi9jb21tZW50LXJlcGxpZXMtaXRlbS1VZ3l5RXFhQlhPS2dvaTRjZjdsNEFhQUJBZw%3D%3D"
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
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 100 requests/minute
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
    "video_id": "dQw4w9WgXcQ",
    "title": "Rick Astley - Never Gonna Give You Up (Official Video) (4K Remaster)",
    "description": "The official video for “Never Gonna Give You Up” by Rick Astley. Never: The Autobiography 📚 OUT NOW! Follow this link to get your copy and listen to Rick’s ‘Never’ playlist ❤️ #RickAstleyNever https://linktr.ee/rickastleynever “Never Gonna Give You Up” was a global smash on its release in July 1987, topping the charts in 25 countries including Rick’s native UK and the US Billboard Hot 100. It…",
    "channel_id": "UCuAXFkgsw1L7xaCfnd5JJOw",
    "channel_title": "Rick Astley",
    "publish_date": "2009-10-24",
    "category": "Music",
    "duration_seconds": 213,
    "high_res_thumbnail_urls": [
      "https://i.ytimg.com/vi/dQw4w9WgXcQ/maxresdefault.jpg",
      "https://i.ytimg.com/vi_webp/dQw4w9WgXcQ/maxresdefault.webp"
    ],
    "tags_keywords": [
      "rick astley",
      "Never Gonna Give You Up",
      "nggyu",
      "never gonna give you up lyrics",
      "rick rolled"
    ],
    "view_count": 1847018240,
    "like_count": 19542098,
    "comment_count": 2400000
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).

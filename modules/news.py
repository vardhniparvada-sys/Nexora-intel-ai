import requests
import feedparser
import calendar
from datetime import datetime, timezone

NEWS_SOURCES = {
    "OpenAI": "https://openai.com/news/rss.xml",
    "Google DeepMind": "https://deepmind.google/blog/rss.xml",
    "Google AI": "https://blog.google/technology/ai/rss/",
    "NVIDIA": "https://blogs.nvidia.com/feed/",
    "TechCrunch AI": "https://techcrunch.com/category/artificial-intelligence/feed/",
    "The Verge AI": "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml",
    "Google Research": "https://research.google/blog/rss/",
    "Microsoft Research": "https://www.microsoft.com/en-us/research/feed/",
    "Microsoft Azure": "https://azure.microsoft.com/en-us/blog/feed/",
    "Amazon": "https://aws.amazon.com/blogs/machine-learning/feed/",
    "Amazon Science": "https://www.amazon.science/index.rss",
    "Meta": "https://engineering.fb.com/feed/",
    "Apple": "https://www.apple.com/newsroom/rss-feed.rss",
    "Apple ML Research": "https://machinelearning.apple.com/rss.xml",
    "NVIDIA Developer": "https://developer.nvidia.com/blog/feed",
}


def fetch_news():
    all_news = []
    errors = []

    for source, feed_url in NEWS_SOURCES.items():
        try:
            response = requests.get(
                feed_url,
                timeout=15,
                headers={"User-Agent": "NEXORA-INTEL-AI/1.0"}
            )
            response.raise_for_status()

            feed = feedparser.parse(response.content)

            if feed.bozo and not feed.entries:
                errors.append(source)
                continue

            for entry in feed.entries[:15]:
                published = "Date not provided"
                timestamp = 0

                if entry.get("published_parsed"):
                    timestamp = calendar.timegm(
                        entry.published_parsed
                    )
                    published = datetime.fromtimestamp(
                        timestamp, timezone.utc
                    ).strftime("%d %b %Y, %H:%M UTC")

                all_news.append({
                    "title": entry.get("title", "No title"),
                    "link": entry.get("link", ""),
                    "source": source,
                    "published": published,
                    "timestamp": timestamp,
                    "summary": entry.get("summary", "")
                })

        except Exception:
            errors.append(source)

    # Remove duplicate articles
    unique_news = {}
    for item in all_news:
        key = item["link"] or (
            item["source"] + item["title"]
        )
        unique_news[key] = item

    # Latest published articles first
    news = sorted(
        unique_news.values(),
        key=lambda x: x["timestamp"],
        reverse=True
    )

    return news, errors
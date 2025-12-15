import requests
from datetime import datetime, timedelta
from config import Config

def fetch_real_estate_news(posted_articles=[]):
    """
    Fetch real estate news articles focused on agent/brokerage issues,
    horror stories, and bad experiences.

    Args:
        posted_articles: List of URLs already posted to avoid duplicates

    Returns:
        List of article dictionaries with 'title', 'url', 'description', 'published_at'
    """
    config = Config()

    # Search queries targeting problematic agent/brokerage stories
    search_queries = [
        'real estate agent horror story',
        'bad real estate agent experience',
        'real estate brokerage scandal',
        'buyer seller agent complaint',
        'real estate agent lawsuit',
        'realtor misconduct',
        'real estate agent fraud',
        'homebuyer nightmare realtor'
    ]

    all_articles = []

    # Use NewsAPI if API key is provided
    if config.NEWS_API_KEY:
        all_articles = fetch_from_newsapi(config.NEWS_API_KEY, search_queries, posted_articles)

    # Fallback or supplement with Google News RSS (no API key needed)
    if len(all_articles) < 5:
        all_articles.extend(fetch_from_google_news(search_queries, posted_articles))

    # Filter out already posted articles
    new_articles = [a for a in all_articles if a['url'] not in posted_articles]

    return new_articles

def fetch_from_newsapi(api_key, queries, posted_articles):
    """Fetch articles from NewsAPI.org"""
    articles = []

    try:
        for query in queries:
            url = 'https://newsapi.org/v2/everything'
            params = {
                'q': query,
                'apiKey': api_key,
                'language': 'en',
                'sortBy': 'publishedAt',
                'from': (datetime.now() - timedelta(days=7)).isoformat(),
                'pageSize': 10
            }

            response = requests.get(url, params=params, timeout=10)

            if response.status_code == 200:
                data = response.json()
                for article in data.get('articles', []):
                    if article['url'] not in posted_articles:
                        articles.append({
                            'title': article['title'],
                            'url': article['url'],
                            'description': article.get('description', ''),
                            'published_at': article.get('publishedAt', ''),
                            'source': article.get('source', {}).get('name', 'Unknown')
                        })

            # Limit to prevent too many API calls
            if len(articles) >= 10:
                break

    except Exception as e:
        print(f"NewsAPI error: {str(e)}")

    return articles

def fetch_from_google_news(queries, posted_articles):
    """
    Fetch articles from Google News RSS feed.
    This is a free alternative that doesn't require an API key.
    """
    articles = []

    try:
        import feedparser

        for query in queries:
            # Google News RSS URL
            url = f'https://news.google.com/rss/search?q={query.replace(" ", "+")}&hl=en-US&gl=US&ceid=US:en'

            feed = feedparser.parse(url)

            for entry in feed.entries[:5]:  # Limit to 5 per query
                if entry.link not in posted_articles:
                    articles.append({
                        'title': entry.title,
                        'url': entry.link,
                        'description': entry.get('summary', ''),
                        'published_at': entry.get('published', ''),
                        'source': entry.get('source', {}).get('title', 'Google News')
                    })

            # Limit results
            if len(articles) >= 10:
                break

    except Exception as e:
        print(f"Google News RSS error: {str(e)}")

    return articles

def test_news_fetcher():
    """Test function to see what articles are found."""
    articles = fetch_real_estate_news()
    print(f"Found {len(articles)} articles:\n")

    for i, article in enumerate(articles[:5], 1):
        print(f"{i}. {article['title']}")
        print(f"   URL: {article['url']}")
        print(f"   Source: {article.get('source', 'Unknown')}")
        print()

if __name__ == "__main__":
    test_news_fetcher()

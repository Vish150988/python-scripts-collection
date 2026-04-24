
import feedparser

def parse_rss(feed_url):
    \"""Parses an RSS feed and returns the titles of the entries. Requires 'feedparser'.\"""
    feed = feedparser.parse(feed_url)
    return [entry.title for entry in feed.entries]

if __name__ == "__main__":
    # Example feed from the New York Times
    titles = parse_rss('http://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml')
    print("NYT Homepage Titles (first 5):")
    for title in titles[:5]:
        print(f"- {title}")

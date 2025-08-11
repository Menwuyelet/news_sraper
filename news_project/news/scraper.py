import requests
from bs4 import BeautifulSoup
from datetime import date

def scrape_latest_articles():
    url = "https://news.ycombinator.com/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    articles = []
    for row in soup.select(".athing")[:5]:
        title_elem = row.select_one(".titleline a")
        title = title_elem.get_text()
        link = title_elem['href']

        summary = f"Latest Hacker News story: {title}"

        pub_date = date.today()

        articles.append({
            "title": title,
            "publication_date": pub_date,
            "summary": summary,
            "source_url": link,
        })
    return articles
    
from django.core.management.base import BaseCommand
from news.scraper import scrape_latest_articles
from news.models import NewsArticlePage, NewsListPage
from wagtail.models import Site
from django.db import transaction

class Command(BaseCommand):
    help = "Scrape latest news and insert into Wagtail"

    def handle(self, *args, **options):
        site = Site.objects.first()
        homepage = site.root_page

        # Try to get the NewsListPage under the homepage, or create it
        news_list = NewsListPage.objects.filter(slug="news").first()
        if not news_list:
            news_list = NewsListPage(title="News", slug="news")
            homepage.add_child(instance=news_list)
            news_list.save_revision().publish()

        articles = scrape_latest_articles()

        with transaction.atomic():
            for article in articles:
                existing_page = NewsArticlePage.objects.filter(title=article['title']).first()
                if existing_page:
                    # Update existing page fields if you want
                    existing_page.publication_date = article['publication_date']
                    existing_page.summary = article['summary']
                    existing_page.source_url = article['source_url']
                    existing_page.save_revision().publish()
                    self.stdout.write(f"Updated: {article['title']}")
                else:
                    page = NewsArticlePage(
                        title=article['title'],
                        publication_date=article['publication_date'],
                        summary=article['summary'],
                        source_url=article['source_url']
                    )
                    news_list.add_child(instance=page)
                    page.save_revision().publish()
                    self.stdout.write(self.style.SUCCESS(f"Added: {article['title']}"))

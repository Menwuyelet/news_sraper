from django.db import models
from wagtail.models import Page
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel

# Create your models here.

class NewsArticlePage(Page):
    publication_date = models.DateField()
    summary = models.TextField()
    source_url = models.URLField()

    content_panels = Page.content_panels + [
        FieldPanel('publication_date'),
        FieldPanel('summary'),
        FieldPanel('source_url')
    ]


class NewsListPage(Page):
    subpage_types = ['NewsArticlePage']

    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request)
        articles = NewsArticlePage.objects.live().order_by('-publication_date')
        context['articles'] = articles

        return context
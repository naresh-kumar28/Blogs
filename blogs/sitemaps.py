from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Blogs, Category


class StaticViewSitemap(Sitemap):
    priority = 0.8
    changefreq = 'daily'

    def items(self):
        return ['home', 'featured_posts', 'recent_posts']

    def location(self, item):
        return reverse(item)


class CategorySitemap(Sitemap):
    priority = 0.7
    changefreq = 'weekly'

    def items(self):
        return Category.objects.all().order_by('id')

    def lastmod(self, obj):
        return obj.updated_at


class BlogSitemap(Sitemap):
    priority = 0.9
    changefreq = 'weekly'

    def items(self):
        return Blogs.objects.filter(status='Published').order_by('-updated_at')

    def lastmod(self, obj):
        return obj.updated_at

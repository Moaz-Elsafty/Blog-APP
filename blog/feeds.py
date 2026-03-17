import markdown
from django.contrib.syndication.views import Feed
from django.shortcuts import get_object_or_404
from django.template.defaultfilters import truncatewords_html
from django.urls import reverse_lazy
from taggit.models import Tag
from .models import Post

class LatestPostsFeed(Feed):

    # channel elements
    title = 'My blog'
    link = reverse_lazy('blog:post_list')
    description = 'New posts of my blog.'

    # item elements 
    def items(self):
        return Post.published.all()[:5]
    
    def item_title(self, item):
        return item.title
    
    def item_description(self, item):
        return truncatewords_html(markdown.markdown(item.body), 30)
    
    def item_pubdate(self, item):
        return item.publish
    
class TagPostsFeed(Feed):

    def get_object(self, request, tag_slug):
        return get_object_or_404(Tag, slug=tag_slug)
    
    def title(self, obj):
        return f"My blog - Posts tagged with {obj.name}"
    
    def link(self, obj):
        return reverse_lazy('blog:post_list_by_tag', args=[obj.slug])
    
    def description(self, obj):
        return f"New posts tagged with {obj.name} on my blog."
    
    def items(self, obj):
        return Post.published.filter(tags__in=[obj])
    
    def item_title(self, item):
        return item.title
    
    def item_description(self, item):
        return truncatewords_html(markdown.markdown(item.body), 30)

    def item_pubdate(self, item):
        return item.publish
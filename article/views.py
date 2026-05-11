from django.shortcuts import render
from .models import Article
# Create your views here.

def articles__page(request):

    articles = Article.objects.all()
    context = {
        "articles":articles
    }
    return render(request, "index.html", context)

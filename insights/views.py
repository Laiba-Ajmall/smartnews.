from django.db.models import Count
from django.shortcuts import render, get_object_or_404, redirect

from news.models import Article
from .sentiment import analyze_sentiment
from .summarizer import generate_summary

DETAIL_NAME = 'article_detail'   # matches the URL name in news/urls.py


def analyze_article(request, pk):
    a = get_object_or_404(Article, pk=pk)
    text = f"{a.title}. {a.description}. {a.content}"
    a.sentiment, a.sentiment_score = analyze_sentiment(text)
    a.save(update_fields=['sentiment', 'sentiment_score'])
    return redirect(DETAIL_NAME, pk=pk)


def generate_summary_view(request, pk):
    a = get_object_or_404(Article, pk=pk)
    a.summary = generate_summary(f"{a.description}. {a.content}")
    a.save(update_fields=['summary'])
    return redirect(DETAIL_NAME, pk=pk)


def dashboard(request):
    processed = Article.objects.exclude(sentiment='')
    counts = {}
    for r in processed.values('sentiment').annotate(n=Count('id')):
        key = r['sentiment'].lower()          # works for "Positive" or "positive"
        counts[key] = counts.get(key, 0) + r['n']
    return render(request, 'insights/dashboard.html', {
        'total_articles': Article.objects.count(),
        'total_processed': processed.count(),
        'positive': counts.get('positive', 0),
        'negative': counts.get('negative', 0),
        'neutral': counts.get('neutral', 0),
    })
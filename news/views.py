from django.core.cache import cache
from django.core.paginator import Paginator
from django.http import JsonResponse, HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Article
from .services import fetch_and_store_news, is_api_available


def refresh_if_needed(force=False):
    """True = refreshed, False = failed, None = skipped (refreshed recently)."""
    if not force and cache.get("recently_fetched"):
        return None
    ok, _ = fetch_and_store_news()
    if ok:
        cache.set("recently_fetched", True, 600)  # 10 minutes, protects API quota
    return ok


SECTIONS = ["World", "Technology", "Business", "Sport", "Science", "Environment"]


def article_list(request):
    refreshed = refresh_if_needed(force=request.GET.get("refresh") == "1")
    if refreshed is None:
        using_cache = not is_api_available()
    else:
        using_cache = (refreshed is False)

    section = request.GET.get("section", "")
    articles = Article.objects.order_by("-published_at", "-fetched_at")
    if section in SECTIONS:
        articles = articles.filter(source__icontains=section)
    else:
        section = ""

    page_obj = Paginator(articles, 9).get_page(request.GET.get("page"))
    return render(request, "news/article_list.html", {
        "page_obj": page_obj,
        "using_cache": using_cache,
        "section": section,
    })


def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    return render(request, "news/article_detail.html", {"article": article})


def api_status(request):
    return JsonResponse({"online": is_api_available()})


def refresh_news(request):
    ok, count = fetch_and_store_news()
    return JsonResponse({"ok": ok, "count": count})


# ---- TEMPORARY STUBS: delete these when Person B's code is merged ----
def analyze_stub(request, pk):
    messages.info(request, "Analyze feature coming from Person B.")
    return redirect("article_detail", pk=pk)


def summary_stub(request, pk):
    messages.info(request, "Summary feature coming from Person B.")
    return redirect("article_detail", pk=pk)


def dashboard_stub(request):
    return HttpResponse("Dashboard coming from Person B.")

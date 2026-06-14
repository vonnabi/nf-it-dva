import json

from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from assistant.ai import find_news, generate_post
from tasks.views import admin_required
from .forms import PostForm
from .models import Post
from .utils import unique_slug
from core.i18n import active_lang, localized_value, localize_many, localize_object


def _localize_authors(posts, lang):
    for post in posts:
        if post.author:
            post.author.first_name = localized_value(post.author.first_name, lang)
            post.author.last_name = localized_value(post.author.last_name, lang)
    return posts


# ---------- публичная часть ----------

def post_list(request):
    lang = active_lang(request)
    posts = _localize_authors(
        localize_many(Post.objects.filter(is_published=True).select_related('author'), lang, 'posts'),
        lang,
    )
    return render(request, 'public/blog.html', {'posts': posts})


def post_detail(request, slug):
    post = Post.objects.filter(slug=slug, is_published=True).first()
    if not post:
        return redirect('blog')
    lang = active_lang(request)
    localize_object(post, lang, 'posts')
    _localize_authors([post], lang)
    more = _localize_authors(
        localize_many(
            Post.objects.filter(is_published=True).select_related('author').exclude(pk=post.pk)[:3],
            lang,
            'posts',
        ),
        lang,
    )
    return render(request, 'public/post_detail.html', {'post': post, 'more': more})


# ---------- кабинет админа ----------

@admin_required
def blog_admin(request):
    return render(request, 'cabinet/blog_list.html', {'posts': Post.objects.all()})


@admin_required
def blog_create(request):
    form = PostForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        post = form.save(commit=False)
        post.author = request.user
        post.slug = unique_slug(post.title)
        post.created_by_ai = request.POST.get('from_ai') == '1'
        post.source_url = request.POST.get('source_url', '').strip()
        post.save()
        messages.success(request, f'Статтю «{post.title}» збережено.')
        return redirect('blog_admin')
    return render(request, 'cabinet/blog_form.html', {'form': form, 'mode': 'create'})


@admin_required
def blog_edit(request, pk):
    post = get_object_or_404(Post, pk=pk)
    form = PostForm(request.POST or None, request.FILES or None, instance=post)
    if request.method == 'POST' and form.is_valid():
        form.save()  # слаг остаётся прежним — не ломаем ссылки
        messages.success(request, 'Статтю оновлено.')
        return redirect('blog_admin')
    return render(request, 'cabinet/blog_form.html', {'form': form, 'mode': 'edit', 'post': post})


@admin_required
@require_POST
def blog_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    title = post.title
    post.delete()
    messages.success(request, f'Статтю «{title}» видалено.')
    return redirect('blog_admin')


@admin_required
@require_POST
def blog_generate(request):
    """AI-помощник блога: возвращает JSON для заполнения формы (тема или поиск новости)."""
    try:
        body = json.loads(request.body or '{}')
    except (json.JSONDecodeError, AttributeError):
        body = {}
    if body.get('mode') == 'news':
        return JsonResponse(find_news())
    return JsonResponse(generate_post(body.get('prompt', '')))

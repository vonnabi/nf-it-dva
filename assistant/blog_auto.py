"""Автоблог: авто-публикация новостных статей и обновление дат (свежесть).
Запускается планировщиком раз в минуту (или вручную: python manage.py autoblog)."""
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.utils import timezone

from blog.models import Post
from blog.utils import unique_slug
from .ai import find_news
from .models import BlogSettings


def run_news_post():
    """Создаёт и публикует одну новостную статью через AI. Возвращает Post или None."""
    User = get_user_model()
    author = (User.objects.filter(role='admin', is_active=True).first()
              or User.objects.filter(is_superuser=True).first())
    data = find_news()
    if not data.get('content'):
        return None
    return Post.objects.create(
        title=data['title'], excerpt=data['excerpt'], content=data['content'],
        slug=unique_slug(data['title']), author=author,
        is_published=True, created_by_ai=True, source_url=data.get('source_url', ''),
    )


def refresh_dates():
    """Двигает даты опубликованных статей к сегодняшней (свежее → выше).
    Найсвіжіша отримує поточну дату, решта — крок у два дні. Повертає кількість статей."""
    posts = list(Post.objects.filter(is_published=True).order_by('-created_at'))
    now = timezone.localtime()
    for i, post in enumerate(posts):
        Post.objects.filter(pk=post.pk).update(created_at=now - timedelta(days=2 * i))
    return len(posts)


def run_if_due():
    """Вызывается планировщиком раз в минуту."""
    s = BlogSettings.load()
    now = timezone.localtime()

    # свежесть дат — раз в 2 дня
    if s.refresh_dates and (not s.last_refresh_date or (now.date() - s.last_refresh_date).days >= 2):
        count = refresh_dates()
        s.last_refresh_date = now.date()
        s.last_run_info = f'{now.strftime("%d.%m.%Y %H:%M")} — оновлено дати {count} статей'
        s.save()

    # авто-публикация новости — раз в N дней, в заданное время
    if not s.is_enabled:
        return
    if s.last_post_date and (now.date() - s.last_post_date).days < s.post_every_days:
        return
    if now.time() < s.run_time:
        return
    post = run_news_post()
    if post:
        s.last_post_date = now.date()
        s.last_run_info = f'{now.strftime("%d.%m.%Y %H:%M")} — опубліковано статтю «{post.title}»'
        s.save()

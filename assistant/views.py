import json

from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from blog.models import Post
from tasks.views import admin_required
from .ai import generate_task
from .auto import run_generation
from .blog_auto import refresh_dates, run_news_post
from .models import AutoTaskSettings, BlogSettings


@admin_required
@require_POST
def generate(request):
    try:
        prompt = json.loads(request.body).get('prompt', '').strip()
    except (json.JSONDecodeError, AttributeError):
        prompt = ''
    if not prompt:
        return JsonResponse({'error': 'Опишіть завдання.'}, status=400)
    return JsonResponse(generate_task(prompt))


@admin_required
def autotasks(request):
    s = AutoTaskSettings.load()
    if request.method == 'POST':
        if 'run_now' in request.POST:
            messages.success(request, '🤖 ' + run_generation(s))
            return redirect('autotasks')
        s.is_enabled = 'is_enabled' in request.POST
        try:
            s.tasks_per_employee = max(1, min(5, int(request.POST.get('tasks_per_employee', 1))))
        except ValueError:
            s.tasks_per_employee = 1
        try:
            tpw = int(request.POST.get('times_per_week', 7))
            s.times_per_week = tpw if tpw in (1, 2, 3, 7) else 7
        except ValueError:
            s.times_per_week = 7
        if request.POST.get('run_time'):
            s.run_time = request.POST['run_time']
        s.save()
        state = 'увімкнено ✅' if s.is_enabled else 'вимкнено'
        messages.success(request, f'Автозавдання {state}.')
        return redirect('autotasks')
    return render(request, 'cabinet/autotasks.html', {'s': s})


@admin_required
def autoblog(request):
    s = BlogSettings.load()
    if request.method == 'POST':
        if 'post_now' in request.POST:
            post = run_news_post()
            if post:
                messages.success(request, f'📰 Опубліковано статтю: «{post.title}»')
            else:
                messages.error(request, 'Не вдалося створити статтю.')
            return redirect('autoblog')
        if 'refresh_now' in request.POST:
            messages.success(request, f'🔄 Оновлено дати {refresh_dates()} статей.')
            return redirect('autoblog')
        s.is_enabled = 'is_enabled' in request.POST
        s.refresh_dates = 'refresh_dates' in request.POST
        try:
            s.post_every_days = int(request.POST.get('post_every_days', 2))
        except ValueError:
            s.post_every_days = 2
        if request.POST.get('run_time'):
            s.run_time = request.POST['run_time']
        s.save()
        messages.success(request, 'Налаштування автоблогу збережено.')
        return redirect('autoblog')
    return render(request, 'cabinet/autoblog.html', {
        's': s,
        'published': Post.objects.filter(is_published=True).count(),
        'ai_count': Post.objects.filter(created_by_ai=True).count(),
    })

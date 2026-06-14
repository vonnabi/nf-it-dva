from functools import wraps

from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from assistant.forms import AISettingsForm
from assistant.ai import ai_runtime_status, test_ai_connection
from assistant.models import AISettings
from core.forms import PhoneForm, SiteSettingsForm
from core.models import Phone, SiteSettings
from .forms import EmployeeEditForm, EmployeeForm, EmployeePhotoForm, TaskForm
from .models import ChecklistItem, Feedback, Notification, Task, TaskAssignment

User = get_user_model()


def admin_required(view):
    @wraps(view)
    @login_required
    def wrapper(request, *args, **kwargs):
        if not request.user.is_admin_role:
            return redirect('my_tasks')
        return view(request, *args, **kwargs)
    return wrapper


# ---------- общий вход ----------

@login_required
def dashboard(request):
    if request.user.is_admin_role:
        return redirect('task_list')
    return redirect('my_tasks')


# ---------- кабинет админа ----------

@admin_required
def task_list(request):
    all_tasks = list(Task.objects.prefetch_related('assignments__employee', 'assignments__items'))
    tasks = Task.objects.prefetch_related('assignments__employee', 'assignments__items')
    employees = User.objects.filter(role='employee', is_active=True)
    query = request.GET.get('q', '').strip()
    priority = request.GET.get('priority', '')
    employee = request.GET.get('employee', '')
    status = request.GET.get('status', 'all')

    if query:
        tasks = tasks.filter(Q(title__icontains=query) | Q(description__icontains=query))
    if priority in Task.Priority.values:
        tasks = tasks.filter(priority=priority)
    if employee.isdigit():
        tasks = tasks.filter(assignments__employee_id=employee)

    filtered_tasks = list(tasks.distinct())
    active_tasks = [task for task in filtered_tasks if task.total_progress < 100]
    done_tasks = [task for task in filtered_tasks if task.total_progress == 100]
    if status == 'active':
        done_tasks = []
    elif status == 'done':
        active_tasks = []
    elif status == 'overdue':
        active_tasks = [task for task in active_tasks if task.is_overdue]
        done_tasks = []

    done = sum(1 for task in all_tasks if task.total_progress == 100)
    unread_fb = Feedback.objects.filter(is_read=False).exclude(author=request.user).count()
    return render(request, 'cabinet/task_list.html', {
        'active_tasks': active_tasks, 'done_tasks': done_tasks, 'employees': employees,
        'filters': {'q': query, 'priority': priority, 'employee': employee, 'status': status},
        'stats': {'total': len(all_tasks), 'done': done,
                  'overdue': sum(1 for task in all_tasks if task.is_overdue)},
        'unread_fb': unread_fb,
    })


@admin_required
def task_bulk_action(request):
    if request.method != 'POST':
        return redirect('task_list')
    task_ids = request.POST.getlist('tasks')
    tasks = Task.objects.filter(pk__in=task_ids).prefetch_related('assignments__items')
    action = request.POST.get('action')
    count = tasks.count()
    if not count:
        messages.error(request, 'Спочатку оберіть завдання.')
        return redirect('task_list')

    if action == 'complete':
        with transaction.atomic():
            for task in tasks:
                for assignment in task.assignments.all():
                    assignment.items.filter(is_checked=False).update(is_checked=True)
                    if not assignment.is_completed:
                        assignment.is_completed = True
                        assignment.completed_at = timezone.now()
                        assignment.save(update_fields=['is_completed', 'completed_at'])
        messages.success(request, f'Виконано завдань: {count}.')
    elif action == 'delete':
        tasks.delete()
        messages.success(request, f'Видалено завдань: {count}.')
    else:
        messages.error(request, 'Невідома дія.')
    return redirect('task_list')


@admin_required
def task_create(request):
    form = TaskForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        task = form.save(commit=False)
        task.author = request.user
        task.created_by_ai = request.POST.get('from_ai') == '1'
        task.save()
        items = [s.strip() for s in form.cleaned_data['checklist'].splitlines() if s.strip()]
        employees = (User.objects.filter(role='employee', is_active=True)
                     if form.cleaned_data['send_all'] else form.cleaned_data['employees'])
        for emp in employees:
            assignment = TaskAssignment.objects.create(task=task, employee=emp)
            ChecklistItem.objects.bulk_create([
                ChecklistItem(assignment=assignment, text=text, order=i)
                for i, text in enumerate(items)
            ])
            Notification.objects.create(
                user=emp, text=f'Нове завдання: «{task.title}»',
                link=f'/cabinet/my/{assignment.pk}/',
            )
        messages.success(request, f'Завдання надіслано: {employees.count()} працівникам.')
        return redirect('task_list')
    return render(request, 'cabinet/task_form.html', {'form': form})


@admin_required
def task_detail(request, pk):
    task = get_object_or_404(Task.objects.prefetch_related('assignments__items', 'assignments__employee'), pk=pk)
    if request.method == 'POST':  # ответ админа в тред
        assignment = get_object_or_404(TaskAssignment, pk=request.POST.get('assignment'), task=task)
        text = request.POST.get('text', '').strip()
        if text:
            Feedback.objects.create(assignment=assignment, author=request.user, text=text)
            Notification.objects.create(
                user=assignment.employee, text=f'Відповідь адміністратора щодо завдання «{task.title}»',
                link=f'/cabinet/my/{assignment.pk}/',
            )
        return redirect('task_detail', pk=pk)
    Feedback.objects.filter(assignment__task=task).exclude(author=request.user).update(is_read=True)
    return render(request, 'cabinet/task_detail.html', {'task': task})


@admin_required
def inbox(request):
    fb = (Feedback.objects.exclude(author=request.user)
          .select_related('author', 'assignment__task').order_by('-created_at'))
    unread_ids = list(fb.filter(is_read=False).values_list('pk', flat=True))
    response = render(request, 'cabinet/inbox.html', {'feedback': fb, 'unread_ids': unread_ids})
    Feedback.objects.filter(pk__in=unread_ids).update(is_read=True)
    return response


@admin_required
def site_settings_view(request):
    instance = SiteSettings.load()
    ai = AISettings.load()
    form = SiteSettingsForm(instance=instance)
    phone_form = PhoneForm(prefix='phone')
    ai_form = AISettingsForm(instance=ai)
    if request.method == 'POST':
        if 'add_phone' in request.POST:
            phone_form = PhoneForm(request.POST, prefix='phone')
            if phone_form.is_valid():
                phone_form.save()
                messages.success(request, 'Телефон додано.')
                return redirect('site_settings')
        elif 'delete_phone' in request.POST:
            Phone.objects.filter(pk=request.POST['delete_phone']).delete()
            messages.success(request, 'Телефон видалено.')
            return redirect('site_settings')
        elif 'ai_save' in request.POST:
            old_claude, old_openai = ai.api_key, ai.openai_api_key
            ai_form = AISettingsForm(request.POST, instance=ai)
            if ai_form.is_valid():
                obj = ai_form.save(commit=False)
                if ai_form.cleaned_data['clear_claude_key']:
                    obj.api_key = ''
                elif not ai_form.cleaned_data.get('api_key'):
                    obj.api_key = old_claude
                if ai_form.cleaned_data['clear_openai_key']:
                    obj.openai_api_key = ''
                elif not ai_form.cleaned_data.get('openai_api_key'):
                    obj.openai_api_key = old_openai
                obj.save()
                messages.success(request, '🤖 Налаштування AI збережено.')
                return redirect('site_settings')
        elif 'ai_test' in request.POST:
            provider = request.POST.get('ai_test')
            ok, text = test_ai_connection(provider)
            (messages.success if ok else messages.error)(request, text)
            return redirect('site_settings')
        else:
            form = SiteSettingsForm(request.POST, request.FILES, instance=instance)
            if form.is_valid():
                form.save()
                messages.success(request, 'Налаштування сайту збережено.')
                return redirect('site_settings')
    return render(request, 'cabinet/settings.html', {
        'form': form, 'phone_form': phone_form, 'phones': Phone.objects.all(), 'ai_form': ai_form,
        'ai_status': ai_runtime_status(),
    })


@admin_required
def team(request):
    form = EmployeeForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        data = form.cleaned_data
        User.objects.create_user(
            username=data['username'], password=data['password'],
            first_name=data['first_name'], last_name=data['last_name'],
            position=data['position'], role='employee',
            avatar=data.get('avatar'),
        )
        messages.success(request, f'Працівника {data["first_name"]} додано.')
        return redirect('team')
    return render(request, 'cabinet/team.html', {
        'employees': User.objects.filter(role='employee'), 'form': form,
    })


@admin_required
def employee_edit(request, pk):
    employee = get_object_or_404(User, pk=pk, role='employee')
    form = EmployeeEditForm(request.POST or None, request.FILES or None, instance=employee)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, f'Дані працівника {employee.display_name} збережено.')
        return redirect('team')
    return render(request, 'cabinet/employee_edit.html', {'form': form, 'employee': employee})


@admin_required
@require_POST
def employee_delete(request, pk):
    employee = get_object_or_404(User, pk=pk, role='employee')
    name = employee.display_name
    employee.delete()
    messages.success(request, f'Працівника {name} видалено.')
    return redirect('team')


@login_required
def profile(request):
    """Власний профіль: адміністратор редагує все, працівник — лише фотографію."""
    is_admin = request.user.is_admin_role
    form_class = EmployeeEditForm if is_admin else EmployeePhotoForm
    form = form_class(request.POST or None, request.FILES or None, instance=request.user)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Профіль оновлено.')
        return redirect('profile')
    return render(request, 'cabinet/profile.html', {'form': form, 'is_admin': is_admin})


# ---------- кабинет сотрудника ----------

@login_required
def my_tasks(request):
    assignments = (request.user.assignments
                   .select_related('task').prefetch_related('items')
                   .order_by('is_completed', '-created_at'))
    query = request.GET.get('q', '').strip()
    priority = request.GET.get('priority', '')
    status = request.GET.get('status', 'all')
    if query:
        assignments = assignments.filter(
            Q(task__title__icontains=query) | Q(task__description__icontains=query)
        )
    if priority in Task.Priority.values:
        assignments = assignments.filter(task__priority=priority)
    assignments = list(assignments)
    active = [assignment for assignment in assignments if not assignment.is_completed]
    done = [assignment for assignment in assignments if assignment.is_completed]
    if status == 'active':
        done = []
    elif status == 'done':
        active = []
    request.user.notifications.update(is_read=True)
    return render(request, 'cabinet/my_tasks.html', {
        'active': active,
        'done': done,
        'filters': {'q': query, 'priority': priority, 'status': status},
    })


@login_required
def my_tasks_bulk_action(request):
    if request.user.is_admin_role:
        return redirect('task_list')
    if request.method != 'POST':
        return redirect('my_tasks')
    assignment_ids = request.POST.getlist('assignments')
    assignments = request.user.assignments.filter(
        pk__in=assignment_ids, is_completed=False
    ).select_related('task')
    count = assignments.count()
    if not count:
        messages.error(request, 'Спочатку оберіть активні завдання.')
        return redirect('my_tasks')

    with transaction.atomic():
        for assignment in assignments:
            assignment.items.filter(is_checked=False).update(is_checked=True)
            assignment.is_completed = True
            assignment.completed_at = timezone.now()
            assignment.save(update_fields=['is_completed', 'completed_at'])
            Notification.objects.create(
                user=assignment.task.author,
                text=f'{request.user.display_name} виконав(-ла) завдання «{assignment.task.title}»',
                link=f'/cabinet/tasks/{assignment.task_id}/',
            )
    messages.success(request, f'Виконано завдань: {count}.')
    return redirect('my_tasks')


@login_required
def my_task_detail(request, pk):
    assignment = get_object_or_404(
        TaskAssignment.objects.select_related('task').prefetch_related('items', 'feedback__author'),
        pk=pk, employee=request.user)
    if request.method == 'POST':  # написать админу
        text = request.POST.get('text', '').strip()
        if text:
            Feedback.objects.create(assignment=assignment, author=request.user, text=text)
            Notification.objects.create(
                user=assignment.task.author,
                text=f'{request.user.display_name} написав(-ла) щодо завдання «{assignment.task.title}»',
                link=f'/cabinet/tasks/{assignment.task_id}/',
            )
            messages.success(request, 'Повідомлення надіслано адміністратору.')
        return redirect('my_task_detail', pk=pk)
    return render(request, 'cabinet/my_task_detail.html', {'a': assignment})


@login_required
def toggle_item(request, pk):
    """Галочка чек-листа (AJAX, без перезагрузки)."""
    if request.method != 'POST':
        return JsonResponse({'error': 'POST only'}, status=405)
    item = get_object_or_404(ChecklistItem, pk=pk, assignment__employee=request.user)
    item.is_checked = not item.is_checked
    item.save(update_fields=['is_checked'])
    item.assignment.refresh_completed()
    return JsonResponse({
        'checked': item.is_checked,
        'progress': item.assignment.progress,
        'completed': item.assignment.is_completed,
    })

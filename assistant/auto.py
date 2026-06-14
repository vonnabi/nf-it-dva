"""Автоматичний розподіл завдань між працівниками."""
import random

from django.contrib.auth import get_user_model
from django.utils import timezone

from tasks.models import ChecklistItem, Notification, Task, TaskAssignment
from .models import AutoTaskSettings

# Набір шаблонів: заголовок, опис, чекліст і пріоритет.
TASK_POOL = [
    ('Перевірити доступність сайтів клієнтів',
     'Планова щоденна перевірка працездатності клієнтських проєктів.',
     ['Відкрити список активних клієнтів', 'Перевірити доступність кожного сайту',
      'Перевірити SSL-сертифікати', 'Зафіксувати проблеми у звіті'], 'medium'),
    ('Оновити залежності в активному проєкті',
     'Перевірити застарілі пакети й оновити безпечні версії.',
     ['Переглянути список застарілих пакетів', 'Оновити мінорні версії',
      'Запустити тести', 'Закомітити зміни'], 'low'),
    ('Створити резервні копії баз даних',
     'Резервне копіювання всіх робочих баз і перевірка відновлення.',
     ['Запустити резервне копіювання всіх проєктів', 'Перевірити цілісність архіву',
      'Завантажити копію у хмару'], 'high'),
    ('Перевірити швидкість завантаження головних сторінок',
     'Запустити Lighthouse для ключових проєктів і зафіксувати показники.',
     ['Запустити Lighthouse mobile', 'Записати показники в таблицю',
      'Виписати сторінки, що завантажуються довше трьох секунд', 'Запропонувати оптимізації'], 'medium'),
    ('Відповісти на нові заявки із сайту',
     'Опрацювати вхідні заявки та зв’язатися з клієнтами.',
     ['Відкрити список нових заявок', 'Зв’язатися з кожним клієнтом',
      'Позначити заявки опрацьованими'], 'urgent'),
    ('Написати допис для блогу компанії',
     'Коротка стаття про наш стек: Django, дизайн, SEO або автоматизацію.',
     ['Обрати тему', 'Скласти план статті', 'Написати чернетку на 3000 знаків',
      'Підібрати обкладинку'], 'low'),
    ('Перевірити помилки в логах за добу',
     'Переглянути логи робочих проєктів і виправити дрібні помилки.',
     ['Вивантажити логи за 24 години', 'Згрупувати повторювані помилки',
      'Виправити помилки або створити тікети'], 'medium'),
    ('Актуалізувати портфоліо на сайті',
     'Перевірити кейси: знімки екрана, описи та результати.',
     ['Переглянути всі кейси', 'Оновити застарілі знімки екрана',
      'Додати свіжі результати'], 'low'),
    ('Перевірити адаптивність нових сторінок',
     'Переглянути останні зверстані сторінки на телефоні та планшеті.',
     ['Відкрити сторінки на 360px', 'Перевірити на 768px (iPad)',
      'Виписати дефекти верстки', 'Виправити знайдене'], 'medium'),
    ('Провести рев’ю коду відкритих гілок',
     'Переглянути незакриті pull request і залишити зауваження.',
     ['Відкрити список PR', 'Перевірити код за чеклістом',
      'Залишити коментарі', 'Об’єднати готові зміни'], 'medium'),
    ('Протестувати форми в усіх проєктах',
     'Надіслати тестові заявки й переконатися, що листи надходять.',
     ['Надіслати тест із кожного сайту', 'Перевірити пошту та CRM',
      'Виправити форми, що не працюють'], 'high'),
    ('Очистити й оптимізувати робоче середовище',
     'Навести лад у гілках, завданнях, на диску та дошках.',
     ['Видалити об’єднані гілки', 'Закрити застарілі завдання',
      'Звільнити місце на диску'], 'low'),
]


def _generate_one(employee, author):
    """Создаёт одну случайную задачу сотруднику."""
    title, description, checklist, priority = random.choice(TASK_POOL)
    deadline = timezone.localdate() + timezone.timedelta(days=random.randint(1, 3))
    task = Task.objects.create(
        title=title, description=description, author=author,
        priority=priority, deadline=deadline, created_by_ai=True)
    assignment = TaskAssignment.objects.create(task=task, employee=employee)
    ChecklistItem.objects.bulk_create([
        ChecklistItem(assignment=assignment, text=text, order=i)
        for i, text in enumerate(checklist)])
    Notification.objects.create(
        user=employee, text=f'🤖 Автозавдання: «{title}»',
        link=f'/cabinet/my/{assignment.pk}/')
    return task


def run_generation(settings_obj=None):
    """Раздаёт задачи всем сотрудникам. Возвращает текст-итог."""
    User = get_user_model()
    s = settings_obj or AutoTaskSettings.load()
    author = (User.objects.filter(role='admin', is_active=True).first()
              or User.objects.filter(is_superuser=True).first())
    employees = User.objects.filter(role='employee', is_active=True)
    if not author or not employees.exists():
        return 'Немає адміністратора або працівників — розподіл пропущено.'
    count = 0
    for emp in employees:
        for _ in range(s.tasks_per_employee):
            _generate_one(emp, author)
            count += 1
    now = timezone.localtime()
    s.last_run_date = now.date()
    s.last_run_info = f'{now.strftime("%d.%m.%Y %H:%M")} — розподілено {count} завдань ({employees.count()} працівн. × {s.tasks_per_employee})'
    s.save()
    return s.last_run_info


def run_if_due():
    """Вызывается планировщиком раз в минуту."""
    s = AutoTaskSettings.load()
    if not s.is_enabled:
        return
    now = timezone.localtime()
    if s.last_run_date and (now.date() - s.last_run_date).days < s.interval_days:
        return  # ещё не прошёл интервал (раз в неделю → раз в N дней)
    if now.time() < s.run_time:
        return  # ещё рано
    run_generation(s)

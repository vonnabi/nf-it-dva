from django.conf import settings
from django.db import models
from django.utils import timezone


class Task(models.Model):
    class Priority(models.TextChoices):
        LOW = 'low', 'Низький'
        MEDIUM = 'medium', 'Середній'
        HIGH = 'high', 'Високий'
        URGENT = 'urgent', 'Терміновий'

    title = models.CharField('Заголовок', max_length=200)
    description = models.TextField('Опис', blank=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                               related_name='created_tasks', verbose_name='Автор')
    priority = models.CharField('Пріоритет', max_length=10, choices=Priority.choices, default=Priority.MEDIUM)
    deadline = models.DateField('Дедлайн', null=True, blank=True)
    created_by_ai = models.BooleanField('Створено AI-помічником', default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    @property
    def total_progress(self):
        items = ChecklistItem.objects.filter(assignment__task=self)
        total = items.count()
        if not total:
            done = self.assignments.filter(is_completed=True).count()
            all_a = self.assignments.count()
            return int(done / all_a * 100) if all_a else 0
        return int(items.filter(is_checked=True).count() / total * 100)

    @property
    def is_overdue(self):
        return self.deadline and self.deadline < timezone.localdate() and self.total_progress < 100

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Завдання'
        verbose_name_plural = 'Завдання'


class TaskAssignment(models.Model):
    """Задача, отправленная конкретному сотруднику (рассылка = много assignments)."""
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='assignments')
    employee = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                                 related_name='assignments', verbose_name='Працівник')
    is_completed = models.BooleanField('Виконано', default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.task} → {self.employee}'

    @property
    def progress(self):
        total = self.items.count()
        if not total:
            return 100 if self.is_completed else 0
        return int(self.items.filter(is_checked=True).count() / total * 100)

    def refresh_completed(self):
        """Все пункты отмечены → задача выполнена автоматически."""
        done = self.items.exists() and not self.items.filter(is_checked=False).exists()
        if done and not self.is_completed:
            self.is_completed = True
            self.completed_at = timezone.now()
            self.save(update_fields=['is_completed', 'completed_at'])
            Notification.objects.create(
                user=self.task.author,
                text=f'{self.employee.display_name} виконав(-ла) завдання «{self.task.title}»',
                link=f'/cabinet/tasks/{self.task_id}/',
            )
        elif not done and self.is_completed:
            self.is_completed = False
            self.completed_at = None
            self.save(update_fields=['is_completed', 'completed_at'])

    class Meta:
        unique_together = ('task', 'employee')
        ordering = ['-created_at']
        verbose_name = 'Призначення'
        verbose_name_plural = 'Призначення'


class ChecklistItem(models.Model):
    assignment = models.ForeignKey(TaskAssignment, on_delete=models.CASCADE, related_name='items')
    text = models.CharField('Пункт', max_length=300)
    is_checked = models.BooleanField('Отмечен', default=False)
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.text

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'Пункт чекліста'
        verbose_name_plural = 'Чекліст'


class Feedback(models.Model):
    """Обратная связь по задаче: сотрудник ↔ админ."""
    assignment = models.ForeignKey(TaskAssignment, on_delete=models.CASCADE, related_name='feedback')
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    text = models.TextField('Повідомлення')
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.author}: {self.text[:40]}'

    class Meta:
        ordering = ['created_at']
        verbose_name = 'Повідомлення'
        verbose_name_plural = 'Зворотний зв’язок'


class Notification(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications')
    text = models.CharField(max_length=300)
    link = models.CharField(max_length=200, blank=True)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Сповіщення'
        verbose_name_plural = 'Сповіщення'

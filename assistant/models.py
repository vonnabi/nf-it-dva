from django.db import models


class AutoTaskSettings(models.Model):
    """Рубильник автоматической раздачи задач. Единственная запись (singleton)."""
    is_enabled = models.BooleanField('Автозавдання увімкнено', default=False)
    tasks_per_employee = models.PositiveSmallIntegerField(
        'Завдань кожному працівнику', default=1,
        choices=[(i, str(i)) for i in range(1, 6)])
    times_per_week = models.PositiveSmallIntegerField(
        'Скільки разів на тиждень', default=7,
        choices=[(1, '1 раз'), (2, '2 рази'), (3, '3 рази'), (7, 'щодня')])
    run_time = models.TimeField('Час розподілу', default='09:00')
    last_run_date = models.DateField(null=True, blank=True)
    last_run_info = models.CharField(max_length=200, blank=True)

    @property
    def interval_days(self):
        """Сколько дней между раздачами, исходя из «раз в неделю»."""
        return max(1, 7 // self.times_per_week)

    @property
    def schedule_label(self):
        n = self.times_per_week
        if n >= 7:
            return 'щодня'
        return f'{n} {"раз" if n == 1 else "рази"} на тиждень'

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    def __str__(self):
        return 'Налаштування автозавдань'

    class Meta:
        verbose_name = 'Автозавдання'
        verbose_name_plural = 'Автозавдання'


class BlogSettings(models.Model):
    """Рубильник автоблога: авто-публикация новостей и обновление дат. Singleton."""
    is_enabled = models.BooleanField('Автопублікацію увімкнено', default=False)
    post_every_days = models.PositiveSmallIntegerField(
        'Публікувати раз на N днів', default=2,
        choices=[(i, str(i)) for i in (1, 2, 3, 7)])
    run_time = models.TimeField('Час публікації', default='10:00')
    refresh_dates = models.BooleanField('Оновлювати дати статей', default=True)
    last_post_date = models.DateField(null=True, blank=True)
    last_refresh_date = models.DateField(null=True, blank=True)
    last_run_info = models.CharField(max_length=200, blank=True)

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    def __str__(self):
        return 'Налаштування автоблогу'

    class Meta:
        verbose_name = 'Автоблог'
        verbose_name_plural = 'Автоблог'


class AISettings(models.Model):
    """Настройки AI-помощников: провайдер, ключи, модели и навыки. Singleton."""
    provider = models.CharField('Провайдер', max_length=10, default='claude', choices=[
        ('claude', 'Claude (Anthropic)'),
        ('openai', 'OpenAI (ChatGPT)'),
    ])
    api_key = models.CharField('Ключ Claude API', max_length=200, blank=True)
    model = models.CharField('Модель Claude', max_length=40, default='claude-opus-4-8', choices=[
        ('claude-opus-4-8', 'Claude Opus 4.8 — розумніший'),
        ('claude-sonnet-4-6', 'Claude Sonnet 4.6 — швидший і дешевший'),
        ('claude-haiku-4-5', 'Claude Haiku 4.5 — найшвидший'),
    ])
    openai_api_key = models.CharField('Ключ OpenAI API', max_length=200, blank=True)
    openai_model = models.CharField('Модель OpenAI', max_length=40, default='gpt-4o', choices=[
        ('gpt-4o', 'GPT-4o — універсальна'),
        ('gpt-4o-mini', 'GPT-4o mini — швидка й економна'),
        ('gpt-4.1', 'GPT-4.1 — точніша для складних завдань'),
        ('gpt-4.1-mini', 'GPT-4.1 mini — баланс швидкості та якості'),
    ])
    web_search = models.BooleanField('Навичка: вебпошук новин для блогу (лише Claude)', default=True)
    extra_instructions = models.TextField('Додаткові інструкції для AI', blank=True)

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    @property
    def has_claude_key(self):
        return bool(self.api_key.strip())

    @property
    def has_openai_key(self):
        return bool(self.openai_api_key.strip())

    def __str__(self):
        return 'Налаштування AI'

    class Meta:
        verbose_name = 'AI-помічники'
        verbose_name_plural = 'AI-помічники'

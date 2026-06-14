from django.db import models


class Service(models.Model):
    class Category(models.TextChoices):
        WEB = 'web', 'Веброзробка'
        MOBILE = 'mobile', 'Мобільні застосунки'
        DESIGN = 'design', 'Дизайн'
        SEO = 'seo', 'SEO та просування'
        SUPPORT = 'support', 'Підтримка та аутсорсинг'
        AUTO = 'auto', 'Автоматизація'

    title = models.CharField('Назва', max_length=150)
    slug = models.SlugField(unique=True)
    category = models.CharField('Категорія', max_length=20, choices=Category.choices, default=Category.WEB)
    icon = models.CharField('Иконка (emoji)', max_length=10, default='⚡')
    short = models.CharField('Коротко', max_length=250)
    description = models.TextField('Опис')
    price_from = models.CharField('Ціна від', max_length=50, blank=True)
    includes = models.TextField('Що входить (по пункту в рядку)', blank=True)
    tech = models.CharField('Технології (через кому)', max_length=300, blank=True)
    timeline = models.CharField('Термін', max_length=100, blank=True)
    order = models.PositiveIntegerField(default=0)

    @property
    def includes_list(self):
        return [s.strip() for s in self.includes.splitlines() if s.strip()]

    @property
    def tech_list(self):
        return [s.strip() for s in self.tech.split(',') if s.strip()]

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'Послуга'
        verbose_name_plural = 'Послуги'


class Case(models.Model):
    title = models.CharField('Назва проєкту', max_length=150)
    slug = models.SlugField(unique=True)
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True, related_name='cases', verbose_name='Послуга')
    client = models.CharField('Клієнт', max_length=100, blank=True)
    description = models.TextField('Опис')
    result = models.CharField('Результат', max_length=200, blank=True)
    image = models.ImageField('Обкладинка', upload_to='cases/', blank=True, null=True)
    year = models.PositiveIntegerField('Рік', default=2026)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-year', 'id']
        verbose_name = 'Кейс'
        verbose_name_plural = 'Портфолио'

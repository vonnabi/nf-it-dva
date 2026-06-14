from django.db import models


class SiteSettings(models.Model):
    """Настройки сайта — единственная запись (singleton). Управляется из кабинета админа."""
    site_name = models.CharField('Назва сайту', max_length=100, default='NF IT два')
    tagline = models.CharField('Слоган', max_length=200, default='Створюємо цифрові продукти нового покоління')
    default_language = models.CharField('Мова сайту за замовчуванням', max_length=2, default='uk', choices=[
        ('uk', 'Українська'), ('en', 'English'), ('de', 'Deutsch'),
    ])
    logo = models.ImageField('Логотип', upload_to='logo/', blank=True, null=True)
    email = models.EmailField('Email', blank=True, default='hello@nfit.dev')
    address = models.CharField('Адреса', max_length=200, blank=True)
    telegram = models.CharField('Telegram', max_length=100, blank=True)
    whatsapp = models.CharField('WhatsApp', max_length=100, blank=True)

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    def __str__(self):
        return self.site_name

    class Meta:
        verbose_name = 'Налаштування сайту'
        verbose_name_plural = 'Налаштування сайту'


class Phone(models.Model):
    number = models.CharField('Номер', max_length=30)
    label = models.CharField('Підпис', max_length=50, blank=True)
    order = models.PositiveIntegerField('Порядок', default=0)

    @property
    def tel_href(self):
        return ''.join(ch for ch in self.number if ch.isdigit() or ch == '+')

    def __str__(self):
        return self.number

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'Телефон'
        verbose_name_plural = 'Телефони'


class ContactRequest(models.Model):
    name = models.CharField('Ім’я', max_length=100)
    phone = models.CharField('Телефон', max_length=30)
    email = models.EmailField('Email', blank=True)
    message = models.TextField('Повідомлення', blank=True)
    service = models.CharField('Послуга', max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_processed = models.BooleanField('Опрацьовано', default=False)

    def __str__(self):
        return f'{self.name} — {self.phone}'

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'

from django.conf import settings
from django.db import models


class Post(models.Model):
    title = models.CharField('Заголовок', max_length=200)
    slug = models.SlugField(unique=True)
    excerpt = models.CharField('Анонс', max_length=300)
    content = models.TextField('Текст')
    image = models.ImageField('Обкладинка', upload_to='blog/', blank=True, null=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField('Дата', auto_now_add=True)
    is_published = models.BooleanField('Опубліковано', default=True)
    created_by_ai = models.BooleanField('Створено AI-помічником', default=False)
    source_url = models.URLField('Джерело новини', blank=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Стаття'
        verbose_name_plural = 'Статті'

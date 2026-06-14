"""Утилиты блога: генерация уникального ASCII-слага из заголовка (в т.ч. кириллицы)."""
from django.utils.text import slugify

from .models import Post

_TRANSLIT = {
    'а': 'a', 'б': 'b', 'в': 'v', 'г': 'g', 'д': 'd', 'е': 'e', 'ё': 'e', 'ж': 'zh',
    'з': 'z', 'и': 'i', 'й': 'i', 'к': 'k', 'л': 'l', 'м': 'm', 'н': 'n', 'о': 'o',
    'п': 'p', 'р': 'r', 'с': 's', 'т': 't', 'у': 'u', 'ф': 'f', 'х': 'h', 'ц': 'c',
    'ч': 'ch', 'ш': 'sh', 'щ': 'sch', 'ъ': '', 'ы': 'y', 'ь': '', 'э': 'e', 'ю': 'yu', 'я': 'ya',
}


def _translit(text: str) -> str:
    return ''.join(_TRANSLIT.get(ch, ch) for ch in text.lower())


def unique_slug(title: str, instance_pk=None) -> str:
    base = slugify(_translit(title)) or 'post'
    slug, i = base, 2
    qs = Post.objects.exclude(pk=instance_pk) if instance_pk else Post.objects.all()
    while qs.filter(slug=slug).exists():
        slug = f'{base}-{i}'
        i += 1
    return slug

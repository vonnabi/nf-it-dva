"""AI-помічник перетворює фразу адміністратора на готове завдання.

Якщо задано API-ключ і встановлено потрібний пакет, використовується зовнішній AI.
Інакше працює офлайн-режим на евристиках.
"""
import json
import importlib.util
import random
import re
from datetime import timedelta

from django.conf import settings
from django.utils import timezone

SYSTEM_PROMPT = (
    'Ти — помічник керівника IT-компанії. Перетвори фразу на завдання для працівників. '
    'Відповідай ЛИШЕ валідним JSON без пояснень: '
    '{"title": "...", "description": "...", "checklist": ["...", "..."], '
    '"priority": "low|medium|high|urgent", "deadline": "YYYY-MM-DD або null"}. '
    'Чекліст має містити 3–6 конкретних кроків. Пиши українською.'
)


def _ai_config():
    """Конфиг AI-помощников из настроек; фолбэк на переменную окружения."""
    cfg = {
        'provider': 'claude',
        'claude_key': settings.ANTHROPIC_API_KEY, 'claude_model': 'claude-opus-4-8',
        'openai_key': '', 'openai_model': 'gpt-4o',
        'web': True, 'extra': '',
    }
    try:
        from .models import AISettings
        s = AISettings.load()
        cfg.update(
            provider=s.provider,
            claude_key=s.api_key.strip() or settings.ANTHROPIC_API_KEY,
            claude_model=s.model,
            openai_key=s.openai_api_key.strip(),
            openai_model=s.openai_model,
            web=s.web_search, extra=s.extra_instructions.strip(),
        )
    except Exception:
        pass  # таблица ещё не мигрирована и т.п.
    return cfg


def _resolve_provider(cfg):
    """Выбранный провайдер, если у него есть ключ; иначе другой с ключом; иначе None."""
    order = ('openai', 'claude') if cfg['provider'] == 'openai' else ('claude', 'openai')
    for prov in order:
        if prov == 'claude' and cfg['claude_key']:
            return 'claude'
        if prov == 'openai' and cfg['openai_key']:
            return 'openai'
    return None


def ai_runtime_status():
    """Стан ключів і SDK без мережевого запиту та розкриття секретів."""
    cfg = _ai_config()
    return {
        'active_provider': _resolve_provider(cfg),
        'claude': {
            'has_key': bool(cfg['claude_key']),
            'sdk': importlib.util.find_spec('anthropic') is not None,
            'model': cfg['claude_model'],
        },
        'openai': {
            'has_key': bool(cfg['openai_key']),
            'sdk': importlib.util.find_spec('openai') is not None,
            'model': cfg['openai_model'],
        },
    }


def test_ai_connection(provider):
    """Виконує короткий реальний запит до вибраного провайдера."""
    cfg = _ai_config()
    if provider == 'claude':
        if not cfg['claude_key']:
            return False, 'Ключ Claude не задано.'
        if importlib.util.find_spec('anthropic') is None:
            return False, 'Пакет anthropic не встановлено.'
        try:
            text = _claude_chat(
                'Відповідай лише словом OK.', 'Перевірка підключення.',
                False, cfg['claude_key'], cfg['claude_model'], max_tokens=16,
            )
        except Exception as exc:
            return False, _connection_error('Claude', exc)
        return (True, f'Claude підключено, модель {cfg["claude_model"]}.') if text else (
            False, 'Claude не повернув відповідь.')
    if provider == 'openai':
        if not cfg['openai_key']:
            return False, 'Ключ OpenAI не задано.'
        if importlib.util.find_spec('openai') is None:
            return False, 'Пакет openai не встановлено.'
        try:
            text = _openai_chat(
                'Відповідай JSON: {"status":"ok"}.', 'Перевірка підключення.',
                cfg['openai_key'], cfg['openai_model'], max_tokens=32,
            )
        except Exception as exc:
            return False, _connection_error('OpenAI', exc)
        return (True, f'OpenAI підключено, модель {cfg["openai_model"]}.') if text else (
            False, 'OpenAI не повернув відповідь.')
    return False, 'Невідомий AI-провайдер.'


def _connection_error(provider, exc):
    text = str(exc).strip().replace('\n', ' ')
    if len(text) > 240:
        text = text[:237] + '...'
    return f'{provider}: підключення не вдалося. {text or exc.__class__.__name__}'


def _with_extra(system: str, extra: str) -> str:
    return f'{system}\n\n{extra}' if extra else system


def _chat_json(cfg, system, user, use_web=False):
    """Запрос к выбранному провайдеру → (имя_провайдера, распарсенный JSON). (None, None) если нет ключей."""
    prov = _resolve_provider(cfg)
    if prov == 'openai':
        text = _openai_chat(system, user, cfg['openai_key'], cfg['openai_model'])
    elif prov == 'claude':
        text = _claude_chat(system, user, use_web, cfg['claude_key'], cfg['claude_model'])
    else:
        return None, None
    match = re.search(r'\{.*\}', text, re.S)
    return prov, json.loads(match.group() if match else text)


def _claude_chat(system, user, use_web, key, model, max_tokens=4000):
    import anthropic
    client = anthropic.Anthropic(api_key=key)
    messages = [{'role': 'user', 'content': user}]
    kwargs = {'model': model, 'max_tokens': max_tokens, 'system': system, 'messages': messages}
    if use_web:
        kwargs['tools'] = [{'type': 'web_search_20260209', 'name': 'web_search'}]
    response = None
    for _ in range(6):  # серверный веб-поиск может вернуть pause_turn — продолжаем
        response = client.messages.create(**kwargs)
        if response.stop_reason == 'pause_turn':
            messages.append({'role': 'assistant', 'content': response.content})
            continue
        break
    return ''.join(b.text for b in response.content if getattr(b, 'type', None) == 'text')


def _openai_chat(system, user, key, model, max_tokens=4000):
    from openai import OpenAI
    client = OpenAI(api_key=key)
    response = client.chat.completions.create(
        model=model,
        messages=[{'role': 'system', 'content': system}, {'role': 'user', 'content': user}],
        response_format={'type': 'json_object'},
        max_tokens=max_tokens,
    )
    return response.choices[0].message.content


def generate_task(prompt: str) -> dict:
    cfg = _ai_config()
    try:
        prov, data = _chat_json(cfg, _with_extra(SYSTEM_PROMPT, cfg['extra']), prompt)
        if data is not None:
            data['source'] = prov
            return _normalize(data, prompt)
    except Exception:
        pass  # при любой ошибке API — офлайн-режим
    return _generate_offline(prompt)


def _generate_offline(prompt: str) -> dict:
    """Офлайн-режим: эвристики вместо нейросети."""
    text = prompt.strip()
    low = text.lower()

    # приоритет
    priority = 'medium'
    if any(w in low for w in ('терміново', 'сьогодні', 'негайно', 'критич', 'asap')):
        priority = 'urgent'
    elif any(w in low for w in ('важливо', 'до завтра', 'високий')):
        priority = 'high'
    elif any(w in low for w in ('не терміново', 'коли буде час', 'потім')):
        priority = 'low'

    # дедлайн
    today = timezone.localdate()
    deadline = None
    weekdays = {'понеділ': 0, 'вівтор': 1, 'серед': 2, 'четвер': 3, 'п’ятниц': 4, 'пятниц': 4, 'субот': 5, 'неділ': 6}
    if 'сьогодні' in low:
        deadline = today
    elif 'завтра' in low:
        deadline = today + timedelta(days=1)
    elif 'тижд' in low:
        deadline = today + timedelta(days=7)
    else:
        for word, wd in weekdays.items():
            if word in low:
                deadline = today + timedelta(days=((wd - today.weekday() - 1) % 7) + 1)
                break

    # заголовок — первое предложение
    first = re.split(r'[.!?\n]', text, 1)[0].strip()
    title = (first[:97] + '…') if len(first) > 100 else (first or 'Нове завдання')
    title = title[0].upper() + title[1:]

    # чек-лист: явные пункты (строки/запятые) или стандартные шаги
    lines = [s.strip(' -•—') for s in text.splitlines()[1:] if s.strip(' -•—')]
    checklist = lines if len(lines) >= 2 else [
        'Вивчити завдання й уточнити деталі',
        'Виконати основну роботу',
        'Перевірити результат',
        'Повідомити про виконання',
    ]

    return _normalize({
        'title': title,
        'description': text,
        'checklist': checklist[:8],
        'priority': priority,
        'deadline': deadline.isoformat() if deadline else None,
        'source': 'offline',
    }, prompt)


def _normalize(data: dict, prompt: str) -> dict:
    return {
        'title': str(data.get('title') or prompt[:100]),
        'description': str(data.get('description') or prompt),
        'checklist': [str(i) for i in (data.get('checklist') or [])][:10],
        'priority': data.get('priority') if data.get('priority') in ('low', 'medium', 'high', 'urgent') else 'medium',
        'deadline': data.get('deadline') or '',
        'source': data.get('source', 'offline'),
    }


# ===================== AI-помощник блога =====================

BLOG_SYSTEM = (
    'Ти — редактор блогу IT-компанії NF IT. Напиши статтю українською за заданою темою. '
    'Відповідай ЛИШЕ валідним JSON без пояснень: '
    '{"title": "...", "excerpt": "...", "content": "..."}. '
    'title — до 90 символів. excerpt — анонс у 1–2 реченнях (до 280 символів). '
    'content — зв’язний текст на 2500–3500 символів, розбитий на абзаци, без markdown-розмітки.'
)

NEWS_SYSTEM = (
    'Ти — редактор блогу IT-компанії NF IT. За допомогою вебпошуку знайди одну свіжу й справді '
    'цікаву новину зі світу IT та технологій за останні дні й напиши про неї статтю українською. '
    'Відповідай ЛИШЕ валідним JSON без пояснень: '
    '{"title": "...", "excerpt": "...", "content": "...", "source_url": "https://..."}. '
    'title — до 90 символів, виразний. excerpt — анонс у 1–2 реченнях. '
    'content — 2000–3200 символів: суть новини, чому це важливо та як стосується бізнесу й розробки. '
    'source_url — посилання на джерело новини.'
)


def generate_post(prompt: str) -> dict:
    """Стаття за темою через вибраного провайдера або офлайн-шаблон."""
    cfg = _ai_config()
    try:
        prov, data = _chat_json(
            cfg, _with_extra(BLOG_SYSTEM, cfg['extra']),
            (prompt or '').strip() or 'Вільна тема з нашого стека: Django, дизайн, SEO, AI.')
        if data is not None:
            return _normalize_post(data, prov)
    except Exception:
        pass
    return _post_offline(prompt)


def find_news() -> dict:
    """Свіжа IT-новина перетворюється на статтю через вебпошук або офлайн-шаблон."""
    cfg = _ai_config()
    provider = _resolve_provider(cfg)
    if not cfg['web'] or provider != 'claude':
        return _news_offline()
    try:
        prov, data = _chat_json(
            cfg, _with_extra(NEWS_SYSTEM, cfg['extra']),
            'Знайди свіжу IT-новину й напиши про неї статтю українською.', use_web=True)
        if data is not None:
            return _normalize_post(data, prov)
    except Exception:
        pass
    return _news_offline()


def _normalize_post(data: dict, source: str) -> dict:
    title = str(data.get('title') or 'Нова стаття').strip()[:200]
    content = str(data.get('content') or '').strip()
    excerpt = str(data.get('excerpt') or '').strip()[:300]
    if not excerpt:
        excerpt = (content[:200].rstrip() + '…') if len(content) > 200 else content
    url = str(data.get('source_url') or '').strip()
    return {
        'title': title,
        'excerpt': excerpt,
        'content': content or excerpt,
        'source_url': url if url.startswith('http') else '',
        'source': source,
    }


_OFFLINE_TOPICS = [
    ('Чому Django прискорює запуск продукту',
     'Готова адмінпанель, ORM і вбудована безпека заощаджують тижні розробки.',
     'Коли бізнесу потрібен результат, а не експерименти, Django допомагає швидше вийти у продакшн. '
     'Готова адмінпанель спрощує керування контентом, ORM прибирає ручну роботу із SQL, а захист від '
     'XSS, CSRF і SQL-ін’єкцій закриває цілий клас вразливостей.\n\n'
     'Ми використовуємо Django для корпоративних сайтів, інтернет-магазинів, внутрішніх порталів і CRM. '
     'Його екосистема покриває оплату, черги, кеш та інтеграції, тому команда зосереджується на логіці '
     'продукту.\n\nРезультат — менше коду, менше помилок і передбачувані терміни.'),
    ('Mobile-first: чому сайт починають із телефона',
     'Понад 70% трафіку надходить зі смартфонів, і це змінює підхід до проєктування.',
     'Mobile-first означає не зменшити десктопну версію, а одразу спроєктувати інтерфейс для малого екрана '
     'та керування пальцем. Спочатку залишаємо головне: пропозицію, кнопку дії та контакти.\n\n'
     'Такий підхід покращує швидкість, поведінкові метрики й позиції в пошуку. Великі інтерактивні елементи '
     'та короткі форми підвищують конверсію саме там, де перебуває більшість користувачів.\n\n'
     'Ми перевіряємо кожну сторінку на 360px, 768px і 1200px+, щоб нею було однаково зручно користуватися.'),
    ('Чатботи й автоматизація: де вони реально заощаджують',
     'Telegram-бот знімає рутину з команди та відповідає клієнтам цілодобово.',
     'Рутинні операції варто автоматизувати. Бот у Telegram приймає заявки, відповідає на типові запитання '
     'та надсилає звіти, звільняючи людей для складніших завдань.\n\n'
     'Окремий напрям — інтеграція AI у процеси компанії: аналіз вільного тексту, автоматичні відповіді '
     'на пошту та створення документів.\n\nПочинати краще з вузького вимірюваного сценарію й розширювати '
     'його після підтвердження користі.'),
    ('SEO без магії: що насправді рухає позиції',
     'Технічний стан сайту, структура та корисний контент важливіші за будь-які секрети.',
     'SEO — це система. Спочатку виправляємо швидкість, індексацію, помилки й мобільну версію. Потім '
     'будуємо структуру під запити, які приводять клієнтів.\n\n'
     'Контент має відповідати на реальні запитання людей. Посилальна стратегія працює лише на основі '
     'якісного сайту та матеріалів.\n\nЩомісяця показуємо прозорий звіт: позиції, трафік і заявки.'),
]

_OFFLINE_NEWS = [
    ('AI-помічники в розробці стають стандартом',
     'Команди дедалі частіше вбудовують AI у робочі процеси: від рев’ю коду до створення тестів.',
     'AI-помічники вже стали щоденним інструментом розробників. Вони допомагають писати й пояснювати код, '
     'знаходити помилки, створювати тести та документацію.\n\n'
     'Для бізнесу це означає швидший цикл розробки й менше рутинного навантаження. Водночас важливо '
     'перевіряти результати, контролювати безпеку та чітко визначати межі застосування.\n\n'
     'Ми допомагаємо впроваджувати AI там, де він дає вимірювану користь.'),
    ('Швидкість сайту знову в центрі уваги пошуковиків',
     'Core Web Vitals і час завантаження безпосередньо впливають на позиції та конверсію.',
     'Пошукові системи посилюють роль користувацького досвіду. Повільний сайт втрачає і позиції, і клієнтів.\n\n'
     'Оптимізація зображень, кешування, охайний фронтенд і швидкий бекенд дають відчутний приріст без '
     'повного переписування продукту.\n\nМи проводимо аудит швидкості та доводимо показники Lighthouse '
     'до зеленої зони — це інвестиція, яка окупається зростанням заявок.'),
]


def _post_offline(prompt: str) -> dict:
    title, excerpt, content = random.choice(_OFFLINE_TOPICS)
    if prompt:
        content = f'Тема: {prompt}.\n\n{content}'
    return _normalize_post(
        {'title': title, 'excerpt': excerpt, 'content': content}, 'offline')


def _news_offline() -> dict:
    title, excerpt, content = random.choice(_OFFLINE_NEWS)
    return _normalize_post(
        {'title': title, 'excerpt': excerpt, 'content': content}, 'offline')

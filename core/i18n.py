"""Легка багатомовність публичного сайта (без gettext).
Мова зберігається в сесії; за замовчуванням береться з налаштувань сайту (SiteSettings.default_language)."""

from .interface_translations import DE, EN
from .content_translations import CONTENT, SITE, VALUE_TRANSLATIONS

# (код, родное название, флаг)
LANGUAGES = [
    ('uk', 'Українська', '🇺🇦'),
    ('en', 'English', '🇬🇧'),
    ('de', 'Deutsch', '🇩🇪'),
]
LANG_CODES = [code for code, _, _ in LANGUAGES]
DEFAULT_LANG = 'uk'

# Переклади рядків інтерфейсу: шапка, футер и hero головної.
STRINGS = {
    # навигация
    'nav_services':   {'uk': 'Послуги',      'en': 'Services',  'de': 'Leistungen'},
    'nav_portfolio':  {'uk': 'Портфоліо',   'en': 'Portfolio', 'de': 'Portfolio'},
    'nav_about':      {'uk': 'Про компанію',  'en': 'About',     'de': 'Über uns'},
    'nav_blog':       {'uk': 'Блог',        'en': 'Blog',      'de': 'Blog'},
    'nav_contacts':   {'uk': 'Контакти',    'en': 'Contacts',  'de': 'Kontakt'},
    'nav_cabinet':    {'uk': 'Кабінет',     'en': 'Dashboard', 'de': 'Konto'},
    # футер
    'footer_sitemap':   {'uk': 'Карта сайту',           'en': 'Sitemap',         'de': 'Sitemap'},
    'footer_contacts':  {'uk': 'Контакти',              'en': 'Contacts',        'de': 'Kontakt'},
    'footer_connect':   {'uk': 'На зв’язку',              'en': 'Get in touch',    'de': 'Kontakt'},
    'footer_accepting': {'uk': 'Беремо нові проєкти', 'en': 'Open for new projects', 'de': 'Offen für neue Projekte'},
    'footer_rights':    {'uk': 'Усі права захищені.',   'en': 'All rights reserved.', 'de': 'Alle Rechte vorbehalten.'},
    # hero головної
    'hero_h1_pre':   {'uk': 'Перетворюємо ідеї на',  'en': 'Turning ideas into',  'de': 'Wir verwandeln Ideen in'},
    'hero_h1_em':    {'uk': 'цифрове зростання',      'en': 'digital growth',      'de': 'digitales Wachstum'},
    'hero_sub':      {'uk': 'Проєктуємо виразні сайти, застосунки та AI-системи, які роблять бізнес швидшим і помітнішим.',
                      'en': 'We craft expressive websites, apps and AI systems that make business faster and more visible.',
                      'de': 'Wir gestalten ausdrucksstarke Websites, Apps und KI-Systeme, die Unternehmen schneller und sichtbarer machen.'},
    'hero_btn_start': {'uk': 'Запустити проєкт',  'en': 'Start a project',  'de': 'Projekt starten'},
    'hero_btn_cases': {'uk': 'Дивитись кейси',     'en': 'View case studies', 'de': 'Cases ansehen'},
    'hero_stat_releases':  {'uk': 'релізів',        'en': 'releases',   'de': 'Releases'},
    'hero_stat_years':     {'uk': '8 років',          'en': '8 years',    'de': '8 Jahre'},
    'hero_stat_expertise': {'uk': 'досвіду',     'en': 'expertise',  'de': 'Erfahrung'},
    'hero_stat_rating':    {'uk': 'середня оцінка', 'en': 'avg. rating', 'de': 'Ø Bewertung'},

    # --- спільні ---
    'common_more':       {'uk': 'Детальніше'},
    'common_read':       {'uk': 'Читати'},
    'common_start_from': {'uk': 'Старт від'},
    'common_specialist': {'uk': 'Спеціаліст'},
    'common_online': {'uk': 'онлайн', 'en': 'online', 'de': 'online'},
    'common_menu': {'uk': 'Меню', 'en': 'Menu', 'de': 'Menü'},
    'common_language': {'uk': 'Мова', 'en': 'Language', 'de': 'Sprache'},
    'footer_made': {'uk': 'Створено з увагою · Берлін', 'en': 'Made with focus · Berlin', 'de': 'Mit Sorgfalt gemacht · Berlin'},

    # --- главная: тикер, послуги, проєкти, журнал, CTA ---
    'home_ticker_support': {'uk': 'підтримка 24/7'},
    'home_ticker_terms':   {'uk': 'фіксовані терміни в договорі'},
    'home_badge': {'uk': 'студія цифрових продуктів · 2026', 'en': 'digital product studio · 2026', 'de': 'Studio für digitale Produkte · 2026'},
    'home_idea_impact': {'uk': 'ідея → результат', 'en': 'idea → impact', 'de': 'Idee → Wirkung'},
    'home_velocity': {'uk': 'ШВИДКІСТЬ ПРОЄКТУ', 'en': 'PROJECT VELOCITY', 'de': 'PROJEKTTEMPO'},
    'home_svc_kicker': {'uk': 'Експертиза NF IT'},
    'home_svc_title':  {'uk': 'Що ми робимо'},
    'home_svc_lead':   {'uk': 'Поєднуємо стратегію, дизайн і розробку в продукти, якими приємно користуватися та легко керувати.'},
    'home_svc_all':    {'uk': 'Усі послуги'},
    'home_cases_title': {'uk': 'Останні проєкти'},
    'home_cases_all':   {'uk': 'Усе портфоліо →'},
    'home_journal_title': {'uk': 'Думки, якими<br>варто поділитися.'},
    'home_journal_lead':  {'uk': 'Практичні нотатки про розробку, дизайн і технології без зайвого інформаційного шуму.'},
    'home_journal_all':   {'uk': 'Усі статті'},
    'home_read_min':      {'uk': '6 хв'},
    'home_cta_kicker': {'uk': 'Почнімо з розмови'},
    'home_cta_title':  {'uk': 'Є ідея?<br><em>Дамо їй імпульс.</em>'},
    'home_cta_lead':   {'uk': 'Розкажіть про задачу. За один робочий день зберемо перші думки, оцінимо масштаб і запропонуємо наступний крок.'},
    'home_cta_step1': {'uk': 'Бриф'},
    'home_cta_step2': {'uk': 'Оцінка'},
    'home_cta_step3': {'uk': 'Старт'},
    'home_cta_newlead':     {'uk': 'Нова заявка'},
    'home_cta_within_hour': {'uk': 'Відповімо протягом години'},
    'home_cta_name':   {'uk': 'Як до вас звертатися'},
    'home_cta_phone':  {'uk': 'Телефон для зв’язку'},
    'home_cta_submit': {'uk': 'Обговорити проєкт'},
    'home_cta_privacy': {'uk': 'Натискаючи кнопку, ви погоджуєтеся з обробкою даних.'},

    # --- страница услуг ---
    'svc_head_title': {'uk': 'Послуги'},
    'svc_head_lead':  {'uk': 'Повний цикл: від ідеї та дизайну до запуску й підтримки'},
    'svc_empty':      {'uk': 'Послуги скоро з’являться.'},

    # --- портфолио ---
    'pf_head_title': {'uk': 'Портфоліо'},
    'pf_head_lead':  {'uk': 'Проєкти, якими ми пишаємося'},
    'pf_all':        {'uk': 'Усі'},
    'pf_empty':      {'uk': 'Кейси скоро з’являться.'},

    # --- о компании ---
    'ab_kicker': {'uk': 'Студія цифрових продуктів'},
    'ab_team_system': {'uk': 'СИСТЕМА КОМАНДИ', 'en': 'TEAM SYSTEM', 'de': 'TEAMSYSTEM'},
    'ab_title':  {'uk': 'Сильна команда.<br><em>Ясний результат.</em>'},
    'ab_lead':   {'uk': 'об’єднує стратегів, дизайнерів та інженерів, щоб перетворювати складні задачі на зручні цифрові продукти.'},
    'ab_m1_num':   {'uk': '01 / підхід'},
    'ab_m1_title': {'uk': 'Не просто пишемо код.<br>Розбираємося в бізнесі.'},
    'ab_m1_p1': {'uk': 'Беремо на себе весь цикл: дослідження, архітектуру, дизайн, розробку, запуск і розвиток продукту після релізу.'},
    'ab_m1_p2': {'uk': 'Працюємо прозоро: фіксуємо цілі, показуємо прогрес щотижня та пояснюємо рішення людською мовою.'},
    'ab_pr1': {'uk': 'Спершу сенс'},
    'ab_pr2': {'uk': 'Потім система'},
    'ab_pr3': {'uk': 'Далі масштаб'},
    'ab_met1': {'uk': 'продуктів запущено'},
    'ab_met2': {'uk': 'практичного досвіду'},
    'ab_met3': {'uk': 'клієнтів повертаються'},
    'ab_met4': {'uk': 'підтримка систем'},
    'ab_team_kicker': {'uk': 'Люди NF IT'},
    'ab_team_title':  {'uk': 'Команда, яка<br>тримає слово.'},
    'ab_team_lead':   {'uk': 'Компактна команда без зайвих рівнів: ви спілкуєтеся напряму з тими, хто ухвалює рішення і робить продукт.'},
    'ab_in_team':  {'uk': 'в команді'},
    'ab_val_kicker': {'uk': 'Наш принцип'},
    'ab_val_title':  {'uk': 'Робити складне<br><em>зрозумілим.</em>'},
    'ab_val1_t': {'uk': 'Відповідальність'},
    'ab_val1_p': {'uk': 'Не ховаємося за процесами. Відповідаємо за підсумковий результат.'},
    'ab_val2_t': {'uk': 'Чесність'},
    'ab_val2_p': {'uk': 'Говоримо про ризики заздалегідь і не продаємо зайвих функцій.'},
    'ab_val3_t': {'uk': 'Допитливість'},
    'ab_val3_p': {'uk': 'Вивчаємо нові інструменти, але використовуємо лише те, що приносить користь.'},

    # --- контакти ---
    'ct_kicker': {'uk': 'Зв’язатися з NF IT'},
    'ct_online': {'uk': 'НА ЗВ’ЯЗКУ', 'en': 'ONLINE', 'de': 'ONLINE'},
    'ct_title':  {'uk': 'Обговорімо<br><em>вашу задачу.</em>'},
    'ct_lead':   {'uk': 'Опишіть ідею кількома словами. Ми поставимо правильні запитання та запропонуємо зрозумілий наступний крок.'},
    'ct_channels':    {'uk': 'Канали зв’язку'},
    'ct_choose':      {'uk': 'Оберіть зручний'},
    'ct_phone_label': {'uk': 'Телефон'},
    'ct_email_label': {'uk': 'Пошта · відповімо протягом години'},
    'ct_tg_label':    {'uk': 'Швидке питання'},
    'ct_available':   {'uk': 'Зараз на зв’язку'},
    'ct_hours':       {'uk': 'Пн–Пт · 09:00–19:00<br>Критична підтримка · 24/7'},
    'ct_newproject':  {'uk': 'Новий проєкт'},
    'ct_form_title':  {'uk': 'Розкажіть<br>про задачу'},
    'ct_f_name':    {'uk': 'Ваше ім’я'},
    'ct_f_phone':   {'uk': 'Телефон'},
    'ct_f_email':   {'uk': 'Email'},
    'ct_f_service': {'uk': 'Напрям'},
    'ct_f_message': {'uk': 'Коротко про проєкт'},
    'ct_submit':    {'uk': 'Надіслати заявку'},

    # --- блог ---
    'bl_title': {'uk': 'Ідеї, практика<br>і <em>технології.</em>'},
    'bl_featured': {'uk': 'ГОЛОВНЕ', 'en': 'FEATURED', 'de': 'EMPFOHLEN'},
    'bl_product_thinking': {'uk': 'продуктове мислення', 'en': 'product thinking', 'de': 'Produktdenken'},
    'bl_engineering_notes': {'uk': 'інженерні нотатки', 'en': 'engineering notes', 'de': 'Engineering-Notizen'},
    'bl_design_systems': {'uk': 'дизайн-системи', 'en': 'design systems', 'de': 'Designsysteme'},
    'bl_knowledge_status': {'uk': 'СТАТУС: ОБМІН ЗНАННЯМИ', 'en': 'STATUS: KNOWLEDGE SHARING', 'de': 'STATUS: WISSEN TEILEN'},
    'bl_lead':  {'uk': 'Пишемо про розробку, дизайн, AI та продуктові рішення без інформаційного шуму.'},
    'bl_read_min':     {'uk': '6 хв читання'},
    'bl_read_article': {'uk': 'Читати статтю'},
    'bl_all_kicker':   {'uk': 'Усі матеріали'},
    'bl_all_title':    {'uk': 'Свіжі записи'},
    'bl_all_lead':     {'uk': 'Коротко й по суті про те, що допомагає створювати сильні цифрові продукти.'},
    'bl_empty':        {'uk': 'Статті скоро з’являться.'},

    # --- детальна услуга ---
    'sd_includes': {'uk': 'Що входить'},
    'sd_how':      {'uk': 'Як ми працюємо'},
    'sd_s1_t': {'uk': 'Дзвінок і бриф'},
    'sd_s1_p': {'uk': 'Слухаємо задачу, ставимо запитання, фіксуємо цілі. Безкоштовно та ні до чого не зобов’язує.'},
    'sd_s2_t': {'uk': 'Кошторис і план'},
    'sd_s2_p': {'uk': 'Через 1–2 дні — точна ціна, терміни за етапами та склад робіт у договорі.'},
    'sd_s3_t': {'uk': 'Робота спринтами'},
    'sd_s3_p': {'uk': 'Щотижня показуємо прогрес. Ви бачите продукт, а не звіти.'},
    'sd_s4_t': {'uk': 'Запуск і підтримка'},
    'sd_s4_p': {'uk': 'Викладаємо, навчаємо команду, залишаємося на зв’язку. Гарантія на код.'},
    'sd_order':     {'uk': 'Замовити'},
    'sd_from':      {'uk': 'від'},
    'sd_term':      {'uk': 'Термін'},
    'sd_get_quote': {'uk': 'Отримати розрахунок'},
    'sd_aside_note': {'uk': 'Відповімо протягом години в робочий час'},
    'sd_cases':     {'uk': 'Кейси за цією послугою'},

    # --- детальна статья ---
    'pd_back':      {'uk': '← Журнал'},
    'pd_in_article': {'uk': 'У статті'},
    'pd_main_idea': {'uk': 'Головна думка'},
    'pd_read_also': {'uk': 'Читайте також'},
    'pd_continue':  {'uk': 'Продовжити читання'},

    # --- категории услуг (Service.Category) ---
    'cat_web':     {'uk': 'Веброзробка'},
    'cat_mobile':  {'uk': 'Мобільні застосунки'},
    'cat_design':  {'uk': 'Дизайн'},
    'cat_seo':     {'uk': 'SEO та просування'},
    'cat_support': {'uk': 'Підтримка та аутсорсинг'},
    'cat_auto':    {'uk': 'Автоматизація'},

    # --- сообщения ---
    'lead_sent': {'uk': 'Заявку надіслано! Ми зв’яжемося з вами найближчим часом.',
                  'en': 'Request sent! We’ll get in touch shortly.',
                  'de': 'Anfrage gesendet! Wir melden uns in Kürze.'},
}

for key, text in EN.items():
    STRINGS[key]['en'] = text
for key, text in DE.items():
    STRINGS[key]['de'] = text


def active_lang(request):
    """Активна мова запиту: із сесії або з налаштувань за замовчуванням."""
    lang = request.session.get('lang')
    if lang not in LANG_CODES:
        from .models import SiteSettings
        lang = SiteSettings.load().default_language
    return normalize(lang)


def message_for(request, key):
    """Локалізоване повідомлення для поточної мови запиту (для flash-сообщений во views)."""
    return translations_for(active_lang(request)).get(key, key)


def with_category_labels(request, services):
    """Додає кожному об’єкту послуги .cat_label — назву категорії активною мовою."""
    tr = translations_for(active_lang(request))
    services = list(services)
    for s in services:
        s.cat_label = tr.get('cat_' + s.category, s.get_category_display())
    return services


def normalize(lang):
    return lang if lang in LANG_CODES else DEFAULT_LANG


def lang_meta(lang):
    """Код, назва та прапор мови."""
    lang = normalize(lang)
    for code, name, flag in LANGUAGES:
        if code == lang:
            return code, name, flag
    return LANGUAGES[0]


def translations_for(lang):
    """Словник {ключ: переклад} для активної мови.
    Резервний варіант: запитана мова → українська → будь-яка."""
    lang = normalize(lang)
    out = {}
    for key, v in STRINGS.items():
        out[key] = v.get(lang) or v.get('uk') or next(iter(v.values()))
    return out


def localize_object(obj, lang, group, key=None):
    """Overlay translated public fields on an in-memory model instance."""
    lang = normalize(lang)
    if lang == DEFAULT_LANG or obj is None:
        return obj
    key = key or getattr(obj, 'slug', None)
    values = CONTENT.get(group, {}).get(key, {}).get(lang, {})
    for field, value in values.items():
        setattr(obj, field, value)
    return obj


def localize_many(objects, lang, group):
    return [localize_object(obj, lang, group) for obj in objects]


def localized_site(settings, lang):
    lang = normalize(lang)
    if lang != DEFAULT_LANG:
        for field, values in SITE.items():
            if values.get(lang):
                setattr(settings, field, values[lang])
    return settings


def localized_value(value, lang):
    return VALUE_TRANSLATIONS.get(value, {}).get(normalize(lang), value)

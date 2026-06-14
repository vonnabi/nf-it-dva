from .i18n import (
    LANG_CODES, LANGUAGES, lang_meta, localized_site, localized_value,
    translations_for,
)
from .models import Phone, SiteSettings


def site_settings(request):
    settings = SiteSettings.load()
    # активный язык: из сессии, иначе язык по умолчанию из настроек
    lang = request.session.get('lang')
    if lang not in LANG_CODES:
        lang = settings.default_language if settings.default_language in LANG_CODES else 'uk'
    code, name, flag = lang_meta(lang)
    settings = localized_site(settings, code)
    phones = list(Phone.objects.all())
    for phone in phones:
        phone.label = localized_value(phone.label, code)
    return {
        'site': settings,
        'site_config': settings,
        'site_phones': phones,
        'current_lang': code,
        'current_lang_name': name,
        'current_lang_flag': flag,
        'languages': LANGUAGES,
        't': translations_for(code),
    }

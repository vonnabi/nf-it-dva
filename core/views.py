from django.contrib import messages
from django.shortcuts import redirect, render

from blog.models import Post
from services.models import Case, Service
from .forms import ContactForm
from .i18n import (
    active_lang, localized_value, localize_many, localize_object, message_for,
    with_category_labels,
)


def _localize_form(form, lang):
    placeholders = {
        'en': {
            'name': 'Your name', 'phone': '+49 30 000000',
            'email': 'email (optional)', 'service': 'Which service interests you?',
            'message': 'Tell us briefly about your project…',
        },
        'de': {
            'name': 'Ihr Name', 'phone': '+49 30 000000',
            'email': 'E-Mail (optional)', 'service': 'Welche Leistung interessiert Sie?',
            'message': 'Erzählen Sie uns kurz von Ihrem Projekt…',
        },
    }
    for name, placeholder in placeholders.get(lang, {}).items():
        form.fields[name].widget.attrs['placeholder'] = placeholder
    return form


def _localize_cases(cases, lang):
    cases = localize_many(cases, lang, 'cases')
    for case in cases:
        localize_object(case.service, lang, 'services')
    return cases


def home(request):
    lang = active_lang(request)
    return render(request, 'public/home.html', {
        'services': localize_many(with_category_labels(request, Service.objects.all()[:6]), lang, 'services'),
        'cases': _localize_cases(Case.objects.select_related('service').all()[:3], lang),
        'posts': localize_many(Post.objects.all()[:3], lang, 'posts'),
        'form': _localize_form(ContactForm(), lang),
    })


def services_list(request):
    lang = active_lang(request)
    return render(request, 'public/services.html', {
        'services': localize_many(with_category_labels(request, Service.objects.all()), lang, 'services'),
    })


def service_detail(request, slug):
    service = Service.objects.filter(slug=slug).first()
    if not service:
        return redirect('services')
    lang = active_lang(request)
    with_category_labels(request, [service])
    localize_object(service, lang, 'services')
    return render(request, 'public/service_detail.html', {
        'service': service,
        'cases': _localize_cases(service.cases.select_related('service').all(), lang),
        'form': _localize_form(ContactForm(initial={'service': service.title}), lang),
    })


def portfolio(request):
    lang = active_lang(request)
    services = localize_many(Service.objects.all(), lang, 'services')
    return render(request, 'public/portfolio.html', {
        'cases': _localize_cases(Case.objects.select_related('service'), lang),
        'services': services,
    })


def about(request):
    from accounts.models import User
    lang = active_lang(request)
    team = list(User.objects.filter(is_active=True).exclude(is_superuser=True))
    for member in team:
        member.first_name = localized_value(member.first_name, lang)
        member.last_name = localized_value(member.last_name, lang)
        member.position = localized_value(member.position, lang)
    return render(request, 'public/about.html', {'team': team})


def contacts(request):
    lang = active_lang(request)
    form = ContactForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Заявку надіслано! Ми зв’яжемося з вами найближчим часом.')
        return redirect('contacts')
    return render(request, 'public/contacts.html', {'form': _localize_form(form, lang)})


def lead_submit(request):
    """Приём формы заявки с любой страницы."""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, message_for(request, 'lead_sent'))
    return redirect(request.META.get('HTTP_REFERER', '/'))


def set_language(request):
    """Переключение языка сайта: сохраняет выбор в сессии и возвращает на ту же страницу."""
    from .i18n import LANG_CODES
    lang = request.POST.get('lang') or request.GET.get('lang')
    if lang in LANG_CODES:
        request.session['lang'] = lang
    nxt = request.POST.get('next') or request.GET.get('next') or request.META.get('HTTP_REFERER') or '/'
    return redirect(nxt)

from django.test import TestCase
from django.urls import reverse

from accounts.models import User
from blog.models import Post
from services.models import Case, Service
from tasks.models import Task, TaskAssignment
from .i18n import STRINGS
from .models import SiteSettings


class PublicPagesTests(TestCase):
    def setUp(self):
        SiteSettings.load()

    def test_main_public_pages_are_available(self):
        for name in ('home', 'services', 'portfolio', 'about', 'blog', 'contacts'):
            with self.subTest(page=name):
                self.assertEqual(self.client.get(reverse(name)).status_code, 200)

    def test_home_uses_current_brand(self):
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'NF IT два')
        self.assertContains(response, 'Перетворюємо ідеї')  # язык по умолчанию — украинский

    def test_blog_post_detail_is_available(self):
        author = User.objects.create_user(username='author', password='pass12345')
        post = Post.objects.create(
            title='Тестовая статья',
            slug='test-article',
            excerpt='Краткое описание',
            content='Основной текст статьи',
            author=author,
        )
        response = self.client.get(reverse('post_detail', args=[post.slug]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, post.title)


class LanguageTests(TestCase):
    def setUp(self):
        SiteSettings.load()  # default_language='uk'

    def test_default_language_is_ukrainian(self):
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'lang="uk"')
        self.assertContains(response, 'Послуги')              # uk nav
        self.assertContains(response, 'Перетворюємо ідеї')    # uk hero

    def test_set_language_switches_and_persists(self):
        redirect = self.client.get(reverse('set_language') + '?lang=en&next=/')
        self.assertRedirects(redirect, '/')
        home = self.client.get(reverse('home'))
        self.assertContains(home, 'lang="en"')
        self.assertContains(home, 'Services')
        self.assertNotContains(home, 'Перетворюємо ідеї')

    def test_invalid_language_ignored(self):
        self.client.get(reverse('set_language') + '?lang=zz')
        self.assertContains(self.client.get(reverse('home')), 'lang="uk"')

    def test_default_language_from_settings(self):
        s = SiteSettings.load()
        s.default_language = 'de'
        s.save()
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'lang="de"')
        self.assertContains(response, 'Leistungen')           # de nav

    def test_settings_form_has_default_language(self):
        from .forms import SiteSettingsForm
        self.assertIn('default_language', SiteSettingsForm().fields)

    def test_page_bodies_stay_uk_when_removed_language_is_requested(self):
        # Українська є мовою за замовчуванням.
        self.assertContains(self.client.get(reverse('contacts')), 'Обговорімо')
        self.assertContains(self.client.get(reverse('about')), 'Сильна команда')
        self.assertContains(self.client.get(reverse('home')), 'Що ми робимо')
        # Вилучений код мови ігнорується.
        self.client.get(reverse('set_language') + '?lang=ru')
        self.assertContains(self.client.get(reverse('contacts')), 'Обговорімо')
        self.assertContains(self.client.get(reverse('home')), 'Що ми робимо')

    def test_every_interface_string_has_english_and_german(self):
        for key, values in STRINGS.items():
            with self.subTest(key=key):
                self.assertIn('en', values)
                self.assertIn('de', values)

    def test_english_localizes_service_content_and_site_tagline(self):
        Service.objects.create(
            title='Корпоративні сайти', slug='sites', category='web',
            short='Сайти й лендинги, що продають',
            description='Український опис', price_from='1500 $',
        )
        self.client.get(reverse('set_language') + '?lang=en&next=/services/')
        response = self.client.get(reverse('services'))
        self.assertContains(response, 'Corporate websites')
        self.assertContains(response, 'Websites and landing pages that drive sales')
        self.assertContains(response, 'We create next-generation digital products')
        self.assertNotContains(response, 'Сайти й лендинги')

    def test_german_localizes_case_and_related_service(self):
        service = Service.objects.create(
            title='Корпоративні сайти', slug='sites', category='web',
            short='Короткий опис', description='Опис',
        )
        Case.objects.create(
            title='Корпоративний сайт «Альфа-Трейд»', slug='alfa-trade',
            service=service, description='Опис кейсу',
            result='Заявки зросли',
        )
        self.client.get(reverse('set_language') + '?lang=de&next=/portfolio/')
        response = self.client.get(reverse('portfolio'))
        self.assertContains(response, 'Unternehmenswebsite für Alfa-Trade')
        self.assertContains(response, 'Unternehmenswebsites')
        self.assertContains(response, '2,4-mal mehr Anfragen')

    def test_post_body_is_localized(self):
        post = Post.objects.create(
            title='Чому ми обираємо Django для серйозних проєктів',
            slug='why-django', excerpt='Український анонс',
            content='Український текст',
        )
        self.client.get(reverse('set_language') + '?lang=en&next=/')
        response = self.client.get(reverse('post_detail', args=[post.slug]))
        self.assertContains(response, 'Why we choose Django for serious projects')
        self.assertContains(response, 'Development speed, security and scalability')
        self.assertNotContains(response, 'Український текст')


class CabinetLanguageTests(TestCase):
    def setUp(self):
        SiteSettings.load()
        self.admin = User.objects.create_user(
            username='cabinet-admin', password='pass12345', role='admin',
        )
        self.employee = User.objects.create_user(
            username='cabinet-employee', password='pass12345', role='employee',
        )

    def set_language(self, lang):
        self.client.get(reverse('set_language') + f'?lang={lang}&next=/cabinet/')

    def test_login_page_uses_selected_language(self):
        self.set_language('de')
        response = self.client.get(reverse('login'))
        self.assertContains(response, 'lang="de"')
        self.assertContains(response, 'Anmelden')
        self.assertContains(response, 'Benutzername')
        self.assertNotContains(response, 'Увійти до системи')

    def test_admin_workspace_and_task_form_are_localized(self):
        self.client.force_login(self.admin)
        self.set_language('en')
        response = self.client.get(reverse('task_create'))
        self.assertContains(response, 'New task')
        self.assertContains(response, 'AI assistant')
        self.assertContains(response, 'Send to')
        self.assertContains(response, 'Create and assign')
        self.assertNotContains(response, 'Нове завдання')

    def test_employee_workspace_is_localized(self):
        self.client.force_login(self.employee)
        self.set_language('de')
        response = self.client.get(reverse('my_tasks'))
        self.assertContains(response, 'Meine Aufgaben')
        self.assertContains(response, 'Aufgabe suchen')
        self.assertContains(response, 'Alle Status')
        self.assertNotContains(response, 'Мої завдання')

    def test_stored_task_content_is_not_translated(self):
        task = Task.objects.create(
            title='Перевірити важливий сайт', description='Авторський опис',
            author=self.admin,
        )
        TaskAssignment.objects.create(task=task, employee=self.employee)
        self.client.force_login(self.employee)
        self.set_language('en')
        response = self.client.get(reverse('my_tasks'))
        self.assertContains(response, 'My tasks')
        self.assertContains(response, 'Перевірити важливий сайт')

    def test_editable_values_are_not_translated(self):
        self.employee.first_name = 'Завдання'
        self.employee.position = 'Працівник'
        self.employee.save()
        self.client.force_login(self.admin)
        self.set_language('en')
        response = self.client.get(reverse('employee_edit', args=[self.employee.pk]))
        self.assertContains(response, 'value="Завдання"')
        self.assertContains(response, 'value="Працівник"')

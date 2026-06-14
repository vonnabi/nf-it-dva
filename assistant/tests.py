from datetime import timedelta
from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from accounts.models import User
from assistant.ai import _resolve_provider, ai_runtime_status, find_news
from assistant.auto import run_if_due
from assistant.models import AISettings, AutoTaskSettings
from tasks.models import Task


class AutoTaskScheduleTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_user(
            'admin-at', password='pass12345', role='admin', is_superuser=True)
        self.emp = User.objects.create_user('emp-at', password='pass12345', role='employee')

    def test_interval_days_and_label(self):
        s = AutoTaskSettings.load()
        for tpw, interval in [(1, 7), (2, 3), (3, 2), (7, 1)]:
            s.times_per_week = tpw
            self.assertEqual(s.interval_days, interval)
        s.times_per_week = 1
        self.assertEqual(s.schedule_label, '1 раз на тиждень')
        s.times_per_week = 7
        self.assertEqual(s.schedule_label, 'щодня')

    def test_view_saves_times_per_week(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse('autotasks'), {
            'is_enabled': 'on', 'tasks_per_employee': '2', 'times_per_week': '3', 'run_time': '09:00'})
        self.assertRedirects(response, reverse('autotasks'))
        s = AutoTaskSettings.load()
        self.assertEqual(s.times_per_week, 3)
        self.assertTrue(s.is_enabled)

    def test_run_if_due_respects_weekly_interval(self):
        s = AutoTaskSettings.load()
        s.is_enabled = True
        s.times_per_week = 1          # раз в неделю → интервал 7 дней
        s.run_time = '00:00'          # время уже наступило
        today = timezone.localdate()
        s.last_run_date = today - timedelta(days=3)
        s.save()
        run_if_due()
        self.assertEqual(Task.objects.count(), 0, 'не должен раздавать раньше интервала')

        s.last_run_date = today - timedelta(days=8)
        s.save()
        run_if_due()
        self.assertTrue(Task.objects.exists(), 'после интервала должен раздать')


class AISettingsTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_user('admin-ai', password='pass12345', role='admin')

    def test_resolve_provider(self):
        none = {'provider': 'claude', 'claude_key': '', 'openai_key': ''}
        self.assertIsNone(_resolve_provider(none))
        self.assertEqual(_resolve_provider({**none, 'claude_key': 'k'}), 'claude')
        # выбран claude, но ключа нет, есть openai → берём openai
        self.assertEqual(_resolve_provider({**none, 'openai_key': 'k'}), 'openai')
        # выбран openai с ключом
        self.assertEqual(_resolve_provider({'provider': 'openai', 'claude_key': '', 'openai_key': 'k'}), 'openai')
        # выбран openai без ключа, есть claude → берём claude
        self.assertEqual(_resolve_provider({'provider': 'openai', 'claude_key': 'k', 'openai_key': ''}), 'claude')
        # оба ключа — приоритет у выбранного
        self.assertEqual(_resolve_provider({'provider': 'openai', 'claude_key': 'a', 'openai_key': 'b'}), 'openai')
        self.assertEqual(_resolve_provider({'provider': 'claude', 'claude_key': 'a', 'openai_key': 'b'}), 'claude')

    def test_ai_save_via_settings(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse('site_settings'), {
            'ai_save': '1', 'provider': 'openai', 'api_key': 'sk-ant-secret',
            'model': 'claude-sonnet-4-6', 'openai_api_key': 'sk-openai-secret',
            'openai_model': 'gpt-4o-mini', 'web_search': 'on', 'extra_instructions': 'пиши кратко'})
        self.assertRedirects(response, reverse('site_settings'))
        s = AISettings.load()
        self.assertEqual(s.provider, 'openai')
        self.assertEqual(s.api_key, 'sk-ant-secret')
        self.assertEqual(s.openai_api_key, 'sk-openai-secret')
        self.assertEqual(s.model, 'claude-sonnet-4-6')
        self.assertEqual(s.openai_model, 'gpt-4o-mini')
        self.assertTrue(s.web_search)
        self.assertEqual(s.extra_instructions, 'пиши кратко')

    def test_blank_key_keeps_existing(self):
        s = AISettings.load()
        s.api_key, s.openai_api_key = 'keepme', 'keepoa'
        s.save()
        self.client.force_login(self.admin)
        response = self.client.post(reverse('site_settings'), {
            'ai_save': '1', 'provider': 'claude', 'api_key': '', 'model': 'claude-opus-4-8',
            'openai_api_key': '', 'openai_model': 'gpt-4o', 'extra_instructions': ''})
        self.assertRedirects(response, reverse('site_settings'))
        s = AISettings.load()
        self.assertEqual(s.api_key, 'keepme')        # пустое поле не стёрло ключ
        self.assertEqual(s.openai_api_key, 'keepoa')

    def test_keys_can_be_cleared_explicitly(self):
        s = AISettings.load()
        s.api_key, s.openai_api_key = 'claude-secret', 'openai-secret'
        s.save()
        self.client.force_login(self.admin)
        response = self.client.post(reverse('site_settings'), {
            'ai_save': '1', 'provider': 'claude', 'api_key': '',
            'model': 'claude-opus-4-8', 'openai_api_key': '',
            'openai_model': 'gpt-4o', 'clear_claude_key': 'on',
            'clear_openai_key': 'on', 'extra_instructions': '',
        })
        self.assertRedirects(response, reverse('site_settings'))
        s.refresh_from_db()
        self.assertEqual(s.api_key, '')
        self.assertEqual(s.openai_api_key, '')

    @patch('assistant.ai.importlib.util.find_spec', return_value=object())
    def test_runtime_status_reports_active_provider(self, _find_spec):
        s = AISettings.load()
        s.provider = 'openai'
        s.openai_api_key = 'secret'
        s.save()
        status = ai_runtime_status()
        self.assertEqual(status['active_provider'], 'openai')
        self.assertTrue(status['openai']['sdk'])

    @patch('tasks.views.test_ai_connection', return_value=(False, 'Ключ OpenAI не задано.'))
    def test_connection_check_shows_result(self, check):
        self.client.force_login(self.admin)
        response = self.client.post(reverse('site_settings'), {'ai_test': 'openai'}, follow=True)
        check.assert_called_once_with('openai')
        self.assertContains(response, 'Ключ OpenAI не задано.')

    @patch('assistant.ai._chat_json')
    def test_news_does_not_fake_web_search_with_openai(self, chat):
        s = AISettings.load()
        s.provider = 'openai'
        s.openai_api_key = 'secret'
        s.web_search = True
        s.save()
        result = find_news()
        chat.assert_not_called()
        self.assertEqual(result['source'], 'offline')
        self.assertEqual(result['source_url'], '')

    def test_settings_page_renders_ai_card(self):
        self.client.force_login(self.admin)
        response = self.client.get(reverse('site_settings'))
        self.assertContains(response, 'AI-помічники')
        self.assertContains(response, 'Активний режим: OFFLINE')

    def test_saved_keys_are_not_rendered_in_html(self):
        s = AISettings.load()
        s.api_key = 'sk-ant-super-secret'
        s.openai_api_key = 'sk-openai-super-secret'
        s.save()
        self.client.force_login(self.admin)
        content = self.client.get(reverse('site_settings')).content.decode()
        self.assertNotIn('sk-ant-super-secret', content)
        self.assertNotIn('sk-openai-super-secret', content)

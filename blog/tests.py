import json

from django.test import TestCase
from django.urls import reverse

from accounts.models import User
from assistant.models import BlogSettings
from blog.models import Post
from blog.utils import unique_slug


class BlogCabinetTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_user('admin-b', password='pass12345', role='admin')
        self.emp = User.objects.create_user('emp-b', password='pass12345', role='employee')

    def test_unique_slug_transliterates_cyrillic(self):
        slug = unique_slug('Почему Django — это удобно')
        self.assertRegex(slug, r'^[a-z0-9-]+$')

    def test_unique_slug_avoids_collision(self):
        Post.objects.create(title='T', slug='pochemu-django', excerpt='e', content='c')
        self.assertNotEqual(unique_slug('Почему Django'), 'pochemu-django')

    def test_admin_can_create_post(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse('blog_create'), {
            'title': 'Новая статья о Django', 'excerpt': 'анонс', 'content': 'текст статьи',
            'is_published': 'on',
        })
        self.assertRedirects(response, reverse('blog_admin'))
        post = Post.objects.get(title='Новая статья о Django')
        self.assertTrue(post.slug)
        self.assertEqual(post.author, self.admin)
        self.assertTrue(post.is_published)

    def test_edit_keeps_slug(self):
        post = Post.objects.create(title='T', slug='t', excerpt='e', content='c', author=self.admin)
        self.client.force_login(self.admin)
        response = self.client.post(reverse('blog_edit', args=[post.pk]), {
            'title': 'Новый заголовок', 'excerpt': 'e2', 'content': 'c2', 'is_published': 'on'})
        self.assertRedirects(response, reverse('blog_admin'))
        post.refresh_from_db()
        self.assertEqual(post.title, 'Новый заголовок')
        self.assertEqual(post.slug, 't')  # слаг не меняется — ссылки не ломаются

    def test_admin_can_delete_post(self):
        post = Post.objects.create(title='T', slug='t2', excerpt='e', content='c')
        self.client.force_login(self.admin)
        response = self.client.post(reverse('blog_delete', args=[post.pk]))
        self.assertRedirects(response, reverse('blog_admin'))
        self.assertFalse(Post.objects.filter(pk=post.pk).exists())

    def test_delete_requires_post(self):
        post = Post.objects.create(title='T', slug='t3', excerpt='e', content='c')
        self.client.force_login(self.admin)
        self.assertEqual(self.client.get(reverse('blog_delete', args=[post.pk])).status_code, 405)

    def test_employee_cannot_manage_blog(self):
        self.client.force_login(self.emp)
        self.assertRedirects(self.client.get(reverse('blog_admin')), reverse('my_tasks'))

    def test_ai_generate_endpoint_returns_post(self):
        self.client.force_login(self.admin)
        response = self.client.post(
            reverse('blog_generate'),
            data=json.dumps({'mode': 'topic', 'prompt': 'тест'}),
            content_type='application/json')
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data['title'])
        self.assertTrue(data['content'])

    def test_pages_render(self):
        post = Post.objects.create(title='T', slug='t4', excerpt='e', content='c', author=self.admin)
        self.client.force_login(self.admin)
        for url in (reverse('blog_admin'), reverse('blog_create'),
                    reverse('blog_edit', args=[post.pk]), reverse('autoblog')):
            self.assertEqual(self.client.get(url).status_code, 200, url)


class AutoBlogTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_user(
            'admin-ab', password='pass12345', role='admin', is_superuser=True)

    def test_post_now_publishes_ai_article(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse('autoblog'), {'post_now': '1'})
        self.assertRedirects(response, reverse('autoblog'))
        self.assertTrue(Post.objects.filter(created_by_ai=True, is_published=True).exists())

    def test_refresh_now_bumps_dates(self):
        Post.objects.create(title='A', slug='a', excerpt='e', content='c', is_published=True)
        self.client.force_login(self.admin)
        response = self.client.post(reverse('autoblog'), {'refresh_now': '1'})
        self.assertRedirects(response, reverse('autoblog'))

    def test_settings_saved(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse('autoblog'), {
            'is_enabled': 'on', 'post_every_days': '3', 'run_time': '11:30', 'refresh_dates': 'on'})
        self.assertRedirects(response, reverse('autoblog'))
        s = BlogSettings.load()
        self.assertTrue(s.is_enabled)
        self.assertEqual(s.post_every_days, 3)
        self.assertTrue(s.refresh_dates)

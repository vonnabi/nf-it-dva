import io

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse

from accounts.models import User
from tasks.models import ChecklistItem, Notification, Task, TaskAssignment


def make_image(name='photo.png'):
    """Крошечный валидный PNG в памяти — для тестов загрузки фотографии."""
    from PIL import Image
    buffer = io.BytesIO()
    Image.new('RGB', (2, 2), '#6f57be').save(buffer, format='PNG')
    return SimpleUploadedFile(name, buffer.getvalue(), content_type='image/png')


class CabinetAccessTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_user(
            username='admin-test', password='pass12345', role='admin'
        )
        self.employee = User.objects.create_user(
            username='employee-test', password='pass12345', role='employee'
        )

    def test_admin_is_sent_to_task_dashboard(self):
        self.client.force_login(self.admin)
        response = self.client.get(reverse('dashboard'))
        self.assertRedirects(response, reverse('task_list'))

    def test_employee_is_sent_to_personal_tasks(self):
        self.client.force_login(self.employee)
        response = self.client.get(reverse('dashboard'))
        self.assertRedirects(response, reverse('my_tasks'))

    def test_employee_cannot_open_admin_task_list(self):
        self.client.force_login(self.employee)
        response = self.client.get(reverse('task_list'))
        self.assertRedirects(response, reverse('my_tasks'))

    def test_admin_can_send_task_to_all_employees(self):
        second_employee = User.objects.create_user(
            username='second-employee', password='pass12345', role='employee'
        )
        self.client.force_login(self.admin)

        response = self.client.post(reverse('task_create'), {
            'title': 'Общая задача',
            'description': 'Проверка рассылки',
            'priority': 'medium',
            'checklist': 'Первый пункт\nВторой пункт',
            'send_all': 'on',
        })

        self.assertRedirects(response, reverse('task_list'))
        task = Task.objects.get(title='Общая задача')
        self.assertSetEqual(
            set(task.assignments.values_list('employee_id', flat=True)),
            {self.employee.pk, second_employee.pk},
        )
        self.assertEqual(Notification.objects.filter(text__contains='Общая задача').count(), 2)

    def test_admin_can_send_task_to_selected_employee(self):
        second_employee = User.objects.create_user(
            username='second-employee', password='pass12345', role='employee'
        )
        self.client.force_login(self.admin)

        response = self.client.post(reverse('task_create'), {
            'title': 'Личная задача',
            'description': '',
            'priority': 'high',
            'checklist': '',
            'employees': [second_employee.pk],
        })

        self.assertRedirects(response, reverse('task_list'))
        assignment = TaskAssignment.objects.get(task__title='Личная задача')
        self.assertEqual(assignment.employee, second_employee)

    def test_admin_can_complete_selected_tasks(self):
        task = Task.objects.create(
            title='Задача для завершения', author=self.admin, priority='medium'
        )
        assignment = TaskAssignment.objects.create(task=task, employee=self.employee)
        item = ChecklistItem.objects.create(assignment=assignment, text='Проверить')
        self.client.force_login(self.admin)

        response = self.client.post(reverse('task_bulk_action'), {
            'tasks': [task.pk],
            'action': 'complete',
        })

        self.assertRedirects(response, reverse('task_list'))
        assignment.refresh_from_db()
        item.refresh_from_db()
        self.assertTrue(assignment.is_completed)
        self.assertTrue(item.is_checked)

    def test_admin_can_delete_selected_tasks(self):
        task = Task.objects.create(
            title='Задача для удаления', author=self.admin, priority='low'
        )
        self.client.force_login(self.admin)

        response = self.client.post(reverse('task_bulk_action'), {
            'tasks': [task.pk],
            'action': 'delete',
        })

        self.assertRedirects(response, reverse('task_list'))
        self.assertFalse(Task.objects.filter(pk=task.pk).exists())

    def test_employee_can_complete_only_own_selected_tasks(self):
        other_employee = User.objects.create_user(
            username='other-employee', password='pass12345', role='employee'
        )
        own_task = Task.objects.create(title='Своя задача', author=self.admin)
        other_task = Task.objects.create(title='Чужая задача', author=self.admin)
        own_assignment = TaskAssignment.objects.create(
            task=own_task, employee=self.employee
        )
        other_assignment = TaskAssignment.objects.create(
            task=other_task, employee=other_employee
        )
        self.client.force_login(self.employee)

        response = self.client.post(reverse('my_tasks_bulk_action'), {
            'assignments': [own_assignment.pk, other_assignment.pk],
        })

        self.assertRedirects(response, reverse('my_tasks'))
        own_assignment.refresh_from_db()
        other_assignment.refresh_from_db()
        self.assertTrue(own_assignment.is_completed)
        self.assertFalse(other_assignment.is_completed)


class TeamManagementTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_user(
            username='admin-test', password='pass12345', role='admin',
            first_name='Анна', last_name='Админова',
        )
        self.employee = User.objects.create_user(
            username='employee-test', password='pass12345', role='employee',
            first_name='Иван', position='Стажёр',
        )

    def test_admin_can_create_employee_with_photo(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse('team'), {
            'username': 'new-emp', 'first_name': 'Пётр', 'last_name': 'Петров',
            'position': 'Дизайнер', 'password': 'pass12345', 'avatar': make_image(),
        })
        self.assertRedirects(response, reverse('team'))
        created = User.objects.get(username='new-emp')
        self.assertEqual(created.role, 'employee')
        self.assertTrue(created.avatar)

    def test_pages_render(self):
        self.client.force_login(self.admin)
        for url in (reverse('team'),
                    reverse('employee_edit', args=[self.employee.pk]),
                    reverse('profile')):
            self.assertEqual(self.client.get(url).status_code, 200, url)
        self.client.force_login(self.employee)
        self.assertEqual(self.client.get(reverse('profile')).status_code, 200)

    def test_admin_can_edit_employee_and_reset_password(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse('employee_edit', args=[self.employee.pk]), {
            'first_name': 'Иван', 'last_name': 'Сидоров',
            'position': 'Разработчик', 'new_password': 'newpass123',
        })
        self.assertRedirects(response, reverse('team'))
        self.employee.refresh_from_db()
        self.assertEqual(self.employee.last_name, 'Сидоров')
        self.assertEqual(self.employee.position, 'Разработчик')
        self.assertTrue(self.employee.check_password('newpass123'))

    def test_edit_without_new_password_keeps_old_one(self):
        self.client.force_login(self.admin)
        self.client.post(reverse('employee_edit', args=[self.employee.pk]), {
            'first_name': 'Иван', 'last_name': '', 'position': 'Тимлид', 'new_password': '',
        })
        self.employee.refresh_from_db()
        self.assertEqual(self.employee.position, 'Тимлид')
        self.assertTrue(self.employee.check_password('pass12345'))

    def test_admin_can_clear_employee_photo(self):
        self.employee.avatar.save('p.png', make_image(), save=True)
        self.client.force_login(self.admin)
        response = self.client.post(reverse('employee_edit', args=[self.employee.pk]), {
            'first_name': 'Иван', 'last_name': '', 'position': 'Стажёр',
            'new_password': '', 'avatar-clear': 'on',
        })
        self.assertRedirects(response, reverse('team'))
        self.employee.refresh_from_db()
        self.assertFalse(self.employee.avatar)

    def test_admin_can_delete_employee(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse('employee_delete', args=[self.employee.pk]))
        self.assertRedirects(response, reverse('team'))
        self.assertFalse(User.objects.filter(pk=self.employee.pk).exists())

    def test_employee_delete_requires_post(self):
        self.client.force_login(self.admin)
        response = self.client.get(reverse('employee_delete', args=[self.employee.pk]))
        self.assertEqual(response.status_code, 405)
        self.assertTrue(User.objects.filter(pk=self.employee.pk).exists())

    def test_employee_cannot_edit_others(self):
        self.client.force_login(self.employee)
        response = self.client.get(reverse('employee_edit', args=[self.employee.pk]))
        self.assertRedirects(response, reverse('my_tasks'))

    def test_admin_can_edit_own_profile(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse('profile'), {
            'first_name': 'Анна', 'last_name': 'Новикова',
            'position': 'Директор', 'new_password': '', 'avatar': make_image(),
        })
        self.assertRedirects(response, reverse('profile'))
        self.admin.refresh_from_db()
        self.assertEqual(self.admin.last_name, 'Новикова')
        self.assertTrue(self.admin.avatar)

    def test_employee_profile_changes_only_photo(self):
        self.client.force_login(self.employee)
        response = self.client.post(reverse('profile'), {
            'first_name': 'ВзломанноеИмя', 'position': 'Босс', 'avatar': make_image(),
        })
        self.assertRedirects(response, reverse('profile'))
        self.employee.refresh_from_db()
        self.assertTrue(self.employee.avatar)          # фото обновилось
        self.assertEqual(self.employee.first_name, 'Иван')   # имя не изменилось
        self.assertEqual(self.employee.position, 'Стажёр')   # должность не изменилась

    def tearDown(self):
        for user in User.objects.all():
            if user.avatar:
                user.avatar.delete(save=False)

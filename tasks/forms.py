from django import forms
from django.contrib.auth import get_user_model

from .models import Task

User = get_user_model()


class TaskForm(forms.ModelForm):
    checklist = forms.CharField(
        label='Чекліст (кожен пункт з нового рядка)',
        widget=forms.Textarea(attrs={'rows': 5, 'placeholder': 'підготувати макет\nзверстати сторінку\nперевірити на телефоні'}),
        required=False,
    )
    employees = forms.ModelMultipleChoiceField(
        label='Кому надіслати',
        queryset=User.objects.filter(role='employee', is_active=True),
        widget=forms.CheckboxSelectMultiple,
        required=False,
    )
    send_all = forms.BooleanField(label='Надіслати всім працівникам', required=False)

    class Meta:
        model = Task
        fields = ['title', 'description', 'priority', 'deadline']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Що потрібно зробити?'}),
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Деталі завдання…'}),
            'deadline': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean(self):
        data = super().clean()
        if not data.get('send_all') and not data.get('employees'):
            raise forms.ValidationError('Оберіть працівників або позначте «Надіслати всім».')
        return data


class EmployeeForm(forms.Form):
    username = forms.CharField(label='Логин', max_length=50)
    first_name = forms.CharField(label='Ім’я', max_length=50)
    last_name = forms.CharField(label='Прізвище', max_length=50, required=False)
    position = forms.CharField(label='Посада', max_length=100, required=False)
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput, min_length=6)
    avatar = forms.ImageField(label='Фотографія', required=False)

    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('Такий логін уже зайнятий.')
        return username


class EmployeeEditForm(forms.ModelForm):
    """Редактирование сотрудника админом или собственного профиля админа.
    Логин не меняется. Новый пароль необязателен — если пусто, остаётся прежний."""
    new_password = forms.CharField(
        label='Новий пароль', widget=forms.PasswordInput(attrs={'autocomplete': 'new-password'}),
        min_length=6, required=False,
        help_text='Залиште порожнім, щоб не змінювати пароль.')

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'position', 'avatar']
        labels = {'first_name': 'Ім’я', 'last_name': 'Прізвище',
                  'position': 'Посада', 'avatar': 'Фотографія'}

    def save(self, commit=True):
        user = super().save(commit=False)
        password = self.cleaned_data.get('new_password')
        if password:
            user.set_password(password)
        if commit:
            user.save()
        return user


class EmployeePhotoForm(forms.ModelForm):
    """Сотрудник меняет в своём профиле только фотографию."""
    class Meta:
        model = User
        fields = ['avatar']
        labels = {'avatar': 'Фотографія'}

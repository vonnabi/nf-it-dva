from django import forms
from .models import ContactRequest, Phone, SiteSettings


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactRequest
        fields = ['name', 'phone', 'email', 'service', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Ваше ім’я', 'autocomplete': 'name', 'aria-label': 'Ваше ім’я'}),
            'phone': forms.TextInput(attrs={'placeholder': '+38 (067) 000-00-00', 'type': 'tel', 'autocomplete': 'tel', 'aria-label': 'Телефон'}),
            'email': forms.EmailInput(attrs={'placeholder': 'email (необов’язково)', 'autocomplete': 'email', 'spellcheck': 'false', 'aria-label': 'Email'}),
            'service': forms.TextInput(attrs={'placeholder': 'Яка послуга вас цікавить?', 'autocomplete': 'off', 'aria-label': 'Послуга'}),
            'message': forms.Textarea(attrs={'placeholder': 'Коротко про завдання…', 'rows': 4, 'aria-label': 'Повідомлення'}),
        }


class SiteSettingsForm(forms.ModelForm):
    class Meta:
        model = SiteSettings
        fields = ['site_name', 'tagline', 'default_language', 'logo', 'email', 'address', 'telegram', 'whatsapp']


class PhoneForm(forms.ModelForm):
    class Meta:
        model = Phone
        fields = ['number', 'label']
        widgets = {
            'number': forms.TextInput(attrs={'placeholder': '+38 (067) 123-45-67', 'type': 'tel', 'aria-label': 'Номер телефону'}),
            'label': forms.TextInput(attrs={'placeholder': 'підпис (відділ продажу…)', 'aria-label': 'Підпис телефону'}),
        }

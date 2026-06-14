from django import forms

from .models import AISettings


class AISettingsForm(forms.ModelForm):
    clear_claude_key = forms.BooleanField(required=False, label='Видалити ключ Claude')
    clear_openai_key = forms.BooleanField(required=False, label='Видалити ключ OpenAI')

    class Meta:
        model = AISettings
        fields = ['provider', 'api_key', 'model', 'openai_api_key', 'openai_model',
                  'web_search', 'extra_instructions']
        widgets = {
            'api_key': forms.PasswordInput(render_value=False, attrs={
                'placeholder': 'sk-ant-…', 'autocomplete': 'new-password'}),
            'openai_api_key': forms.PasswordInput(render_value=False, attrs={
                'placeholder': 'sk-…', 'autocomplete': 'new-password'}),
            'extra_instructions': forms.Textarea(attrs={
                'rows': 3, 'placeholder': 'Наприклад: пиши дружньо, згадуй наші послуги, уникай канцеляризмів'}),
        }

    def clean_api_key(self):
        return self.cleaned_data['api_key'].strip()

    def clean_openai_api_key(self):
        return self.cleaned_data['openai_api_key'].strip()

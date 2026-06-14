from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'excerpt', 'content', 'image', 'is_published']
        labels = {
            'title': 'Заголовок', 'excerpt': 'Анонс', 'content': 'Текст статті',
            'image': 'Обкладинка', 'is_published': 'Опублікувати',
        }
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Про що стаття?'}),
            'excerpt': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Короткий анонс для картки'}),
            'content': forms.Textarea(attrs={'rows': 14, 'placeholder': 'Текст статті…'}),
        }

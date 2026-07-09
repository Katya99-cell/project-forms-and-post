# catalog/forms.py
from django import forms

class ProjectItemForm(forms.Form):
    first_name = forms.CharField(
        max_length=50, 
        label="Имя",
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    last_name = forms.CharField(
        max_length=50, 
        label="Фамилия",
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    email = forms.EmailField(
        label="Электронная почта",
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )
    title = forms.CharField(
        max_length=100,
        label="Название проекта",
        widget=forms.TextInput(attrs={'placeholder': 'Введите название'}),
        error_messages={'required': 'Пожалуйста, заполните это поле!'}
    )
    description = forms.CharField(
        label="Описание проекта",
        widget=forms.Textarea(attrs={'rows': 3, 'placeholder': 'Опишите детали'})
    )
    priority = forms.ChoiceField(
        label="Приоритет",
        choices=[('L', 'Низкий'), ('M', 'Средний'), ('H', 'Высокий')],
        widget=forms.Select()
    )

    # Кастомная проверка валидности названия
    def clean_title(self):
        title = self.cleaned_data.get('title')
        if title and "тест" in title.lower():
            raise forms.ValidationError("Название не должно содержать слово 'тест'.")
        return title

from django import forms

class ProjectItemForm(forms.Form):
    title = forms.CharField(
        max_length=100,
        label="Название проекта",  # <-- ПРОВЕРЬТЕ, ЕСТЬ ЛИ ТУТ ЗАПЯТАЯ
        widget=forms.TextInput(attrs={'placeholder': 'Введите название'}), # <-- И ТУТ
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

    # Скрипт кастомной проверки валидности (контекстная ошибка)
    def clean_title(self):
        title = self.cleaned_data.get('title')
        if "тест" in title.lower():
            raise forms.ValidationError("Название не должно содержать слово 'тест'.")
        return title

from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'completed']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'task-input',
                'placeholder': 'Enter task...'
            }),
            'completed': forms.CheckboxInput(attrs={
                'class': 'task-checkbox'
            })
        }
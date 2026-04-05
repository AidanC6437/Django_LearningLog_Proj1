from django import forms
from .models import *

class TopicForm(forms.ModelForm):
    class Meta:
        model = Topic
        fields = ['text']
        labels = {'text':''}


class EntryForm(forms.ModelForm): #A form for adding new entries to a topic (Practice Exercise)
    class Meta:
        model = Entry
        fields = ['text']
        labels = {'text':''}
        widgets = {'text': forms.Textarea(attrs={'cols': 80})} #This line specifies that the 'text' field in the form should be rendered as a textarea HTML element with 80 columns. Makes the Text Box Larger, basically.
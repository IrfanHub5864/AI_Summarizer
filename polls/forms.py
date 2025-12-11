from django import forms

class AskForm(forms.Form):
    question = forms.CharField(label="Ask AI", max_length=200)

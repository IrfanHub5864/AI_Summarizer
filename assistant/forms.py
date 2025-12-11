# assistant/forms.py
from django import forms
from .models import Feedback

class SummaryForm(forms.Form):
    original_text = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 6, 'placeholder': 'Paste text to summarize...'}),
        label='Text to summarize',
        required=True,
        max_length=20000,
    )

    tone = forms.ChoiceField(
        choices=[
            ('neutral', 'Neutral'),
            ('concise', 'Concise'),
            ('detailed', 'Detailed'),
            ('friendly', 'Friendly'),
        ],
        initial='neutral',
        required=True,
        label='Tone'
    )

    desired_length = forms.IntegerField(
        required=False,
        min_value=10,
        label='Desired summary length (optional)',
        widget=forms.NumberInput(attrs={'placeholder': 'e.g., 50'})
    )

    def clean_original_text(self):
        text = self.cleaned_data.get('original_text', '').strip()
        if len(text) < 10:
            raise forms.ValidationError("Please enter at least 10 characters.")
        return text

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['name', 'email', 'rating', 'comments', 'screenshot']
        widgets = {
            'comments': forms.Textarea(attrs={'rows': 4}),
        }
        labels = {
            'name': 'Full Name',
            'email': 'Email Address',
            'rating': 'Rating (1-5)',
            'comments': 'Your Comments',
            'screenshot': 'Optional Screenshot',
        }
        help_texts = {
            'rating': 'Please rate between 1 (worst) and 5 (best).',
            'screenshot': 'Upload a screenshot if necessary.',
        }

    def clean_rating(self):
        rating = self.cleaned_data.get('rating')
        if rating < 1 or rating > 5:
            raise forms.ValidationError("Rating must be between 1 and 5.")
        return rating


from django.test import TestCase
from django.urls import reverse
from unittest.mock import patch
from .models import Summary

class SummarizeViewTest(TestCase):
    @patch('assistant.views.genai')
    def test_post_creates_summary(self, mock_genai):
        # set up mock client
        mock_client = mock_genai.Client.return_value
        class MockResponse:
            text = "This is a test summary."
        mock_client.models.generate_content.return_value = MockResponse()

        response = self.client.post(reverse('assistant:summarize'), {
            'original_text': "This is the original text to summarize. " * 5,
            'tone': 'concise',
            'desired_length': 30
        }, follow=True)

        # assert summary saved
        self.assertEqual(Summary.objects.count(), 1)
        summary = Summary.objects.first()
        self.assertIn("test summary", summary.summary_text.lower())

        # page redirected to detail
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This is a test summary.")

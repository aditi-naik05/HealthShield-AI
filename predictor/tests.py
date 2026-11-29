from django.test import TestCase, Client
from django.urls import reverse


class PageLoadTests(TestCase):
    """Smoke tests that the core pages render without error."""

    def setUp(self):
        self.client = Client()

    def test_home_page_loads(self):
        response = self.client.get(reverse('predictor:home'))
        self.assertEqual(response.status_code, 200)

    def test_predict_page_loads(self):
        response = self.client.get(reverse('predictor:predict'))
        self.assertEqual(response.status_code, 200)

    def test_about_page_loads(self):
        response = self.client.get(reverse('predictor:about'))
        self.assertEqual(response.status_code, 200)

    def test_result_redirects_without_session_data(self):
        response = self.client.get(reverse('predictor:result'))
        self.assertRedirects(response, reverse('predictor:predict'))

    def test_predict_form_submission_flow(self):
        response = self.client.post(reverse('predictor:predict'), {
            'age': 30,
            'gender': 'male',
            'cover': 10,
            'height': 175,
            'weight': 70,
        })
        self.assertRedirects(response, reverse('predictor:result'))

        result_response = self.client.get(reverse('predictor:result'))
        self.assertEqual(result_response.status_code, 200)
        self.assertIn('r', result_response.context)
        self.assertIn('bmi', result_response.context['r'])

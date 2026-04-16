from django.urls import reverse
from django.test import TestCase
from .models import Candidate


class CandidateViewTests(TestCase):
    def setUp(self):
        self.candidate = Candidate.objects.create(
            name="Test User",
            email="test@example.com",
            phone="1234567890",
            skills="Python, Django",
            experience="3 years",
            education="B.Sc",
            resume_file=None,
        )

    def test_candidate_list_view(self):
        response = self.client.get(reverse('candidate_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test User')

    def test_candidate_detail_view(self):
        response = self.client.get(reverse('candidate_detail', args=[self.candidate.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test User')

    def test_candidate_detail_404(self):
        response = self.client.get(reverse('candidate_detail', args=[9999]))
        self.assertEqual(response.status_code, 404)



# Create your tests here.

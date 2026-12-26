from django.test import TestCase
from .models import Application, Review


class FormsAndApiTests(TestCase):
    def test_pages_open(self):
        for url in ['/', '/teachers/', '/departments/', '/events/', '/rewards/', '/gallery/', '/reviews/', '/contacts/',
                    '/api/departments/', '/api/teachers/', '/api/events/', '/api/rewards/', '/api/gallery/', '/api/reviews/']:
            self.assertEqual(self.client.get(url).status_code, 200, url)

    def test_application(self):
        ok = {'name': 'Айдай', 'phone': '+996 555 123456', 'application_type': 'trial_lesson'}
        self.assertEqual(self.client.post('/api/applications/', ok).status_code, 201)
        self.client.post('/contacts/', ok)
        self.assertEqual(Application.objects.count(), 2)

    def test_bad_application_is_rejected(self):
        for url in ['/', '/contacts/']:
            self.client.post(url, {'name': '', 'phone': 'abc', 'age': 'x'})
        self.assertEqual(Application.objects.count(), 0)

    def test_review_waits_for_moderation(self):
        r = self.client.post('/api/reviews/', {'name': 'Нурбол', 'text': 'Отлично', 'rating': 4})
        self.assertEqual(r.status_code, 201)
        self.assertFalse(Review.objects.get().is_published)
        self.assertEqual(self.client.get('/api/reviews/').json(), [])

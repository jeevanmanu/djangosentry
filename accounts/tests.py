from django.test import TestCase


class AuthFlowTest(TestCase):
    def test_register_logout_login(self):
        self.assertRedirects(self.client.get('/'), '/accounts/login/?next=/')
        password = 'S3cure-pass-123'
        response = self.client.post('/register/', {
            'username': 'asha', 'password1': password, 'password2': password,
        })
        self.assertRedirects(response, '/')
        self.assertRedirects(self.client.post('/accounts/logout/'), '/accounts/login/')
        response = self.client.post('/accounts/login/', {'username': 'asha', 'password': password})
        self.assertRedirects(response, '/')

    def test_mismatched_passwords_rejected(self):
        response = self.client.post('/register/', {
            'username': 'asha', 'password1': 'S3cure-pass-123', 'password2': 'different-456',
        })
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context['form'].errors)

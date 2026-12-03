
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse


class AccountFlowTests(TestCase):

    # Test 1: User registration
    def test_user_registration(self):
        response = self.client.post(
            reverse('register'),
            {
                'username': 'newuser',
                'email': 'newuser@example.com',
                'password1': 'StrongPassword123!',
                'password2': 'StrongPassword123!',
            }
        )

        self.assertTrue(
            User.objects.filter(username='newuser').exists()
        )
        self.assertRedirects(response, reverse('login'))

    # Test 2: User login
    def test_user_login(self):
        User.objects.create_user(
            username='testuser',
            password='StrongPassword123!'
        )

        response = self.client.post(
            reverse('login'),
            {
                'username': 'testuser',
                'password': 'StrongPassword123!',
            }
        )

        self.assertRedirects(response, reverse('dashboard'))
        self.assertTrue(
            '_auth_user_id' in self.client.session
        )

    # Test 3: User logout
    def test_user_logout(self):
        User.objects.create_user(
            username='testuser',
            password='StrongPassword123!'
        )

        self.client.login(
            username='testuser',
            password='StrongPassword123!'
        )

        response = self.client.get(reverse('logout'))

        self.assertRedirects(response, reverse('login'))
        self.assertNotIn(
            '_auth_user_id',
            self.client.session
        )

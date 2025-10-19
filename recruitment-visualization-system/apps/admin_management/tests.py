from django.test import TestCase
from django.urls import reverse
from .models import User, Admin

class AdminManagementTests(TestCase):

    def setUp(self):
        self.admin = Admin.objects.create_user(
            username='admin',
            password='adminpassword'
        )
        self.user = User.objects.create_user(
            username='testuser',
            password='testpassword'
        )

    def test_admin_login(self):
        response = self.client.login(username='admin', password='adminpassword')
        self.assertTrue(response)

    def test_user_management_view(self):
        self.client.login(username='admin', password='adminpassword')
        response = self.client.get(reverse('admin_management:user_management'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'admin_management/user_management.html')

    def test_data_management_view(self):
        self.client.login(username='admin', password='adminpassword')
        response = self.client.get(reverse('admin_management:data_management'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'admin_management/data_management.html')

    def test_system_config_view(self):
        self.client.login(username='admin', password='adminpassword')
        response = self.client.get(reverse('admin_management:system_config'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'admin_management/system_config.html')

    def test_admin_logout(self):
        self.client.login(username='admin', password='adminpassword')
        response = self.client.logout()
        self.assertIsNone(response)  # Logout should not return anything
        response = self.client.get(reverse('admin_management:user_management'))
        self.assertNotEqual(response.status_code, 200)  # Should redirect to login page
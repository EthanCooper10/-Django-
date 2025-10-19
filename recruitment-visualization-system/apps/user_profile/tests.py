from django.test import TestCase
from .models import UserProfile

class UserProfileModelTest(TestCase):
    def setUp(self):
        self.user_profile = UserProfile.objects.create(
            user_id=1,
            skills='Python, Django',
            salary_expectation=60000,
            personal_info='Software Developer'
        )

    def test_user_profile_creation(self):
        self.assertEqual(self.user_profile.user_id, 1)
        self.assertEqual(self.user_profile.skills, 'Python, Django')
        self.assertEqual(self.user_profile.salary_expectation, 60000)
        self.assertEqual(self.user_profile.personal_info, 'Software Developer')

    def test_user_profile_str(self):
        self.assertEqual(str(self.user_profile), 'UserProfile for user_id 1')

    def test_update_skills(self):
        self.user_profile.skills = 'Python, Django, JavaScript'
        self.user_profile.save()
        self.assertEqual(self.user_profile.skills, 'Python, Django, JavaScript')

    def test_salary_expectation_range(self):
        self.user_profile.salary_expectation = 50000
        self.user_profile.save()
        self.assertGreaterEqual(self.user_profile.salary_expectation, 50000)
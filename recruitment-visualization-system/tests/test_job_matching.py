from django.test import TestCase
from apps.job_matching.models import Job, UserProfile
from apps.job_matching.algorithms import match_jobs

class JobMatchingTests(TestCase):

    def setUp(self):
        # Create test user profiles
        self.user1 = UserProfile.objects.create(
            skills='Python, Django',
            salary_expectation=60000,
            location='New York'
        )
        self.user2 = UserProfile.objects.create(
            skills='Java, Spring',
            salary_expectation=70000,
            location='San Francisco'
        )

        # Create test jobs
        self.job1 = Job.objects.create(
            title='Django Developer',
            required_skills='Python, Django',
            salary=65000,
            location='New York'
        )
        self.job2 = Job.objects.create(
            title='Java Developer',
            required_skills='Java, Spring',
            salary=75000,
            location='San Francisco'
        )
        self.job3 = Job.objects.create(
            title='Data Scientist',
            required_skills='Python, Machine Learning',
            salary=80000,
            location='New York'
        )

    def test_match_jobs_for_user1(self):
        matches = match_jobs(self.user1)
        self.assertIn(self.job1, matches)
        self.assertNotIn(self.job2, matches)
        self.assertNotIn(self.job3, matches)

    def test_match_jobs_for_user2(self):
        matches = match_jobs(self.user2)
        self.assertIn(self.job2, matches)
        self.assertNotIn(self.job1, matches)
        self.assertNotIn(self.job3, matches)

    def test_no_matching_jobs(self):
        user3 = UserProfile.objects.create(
            skills='C++, Qt',
            salary_expectation=50000,
            location='Los Angeles'
        )
        matches = match_jobs(user3)
        self.assertEqual(matches, [])
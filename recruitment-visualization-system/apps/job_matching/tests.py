from django.test import TestCase
from .models import Job, UserProfile
from .algorithms import match_jobs

class JobMatchingTests(TestCase):

    def setUp(self):
        # Create test users
        self.user1 = UserProfile.objects.create(
            username='testuser1',
            skills=['Python', 'Django'],
            salary_expectation=60000
        )
        self.user2 = UserProfile.objects.create(
            username='testuser2',
            skills=['Java', 'Spring'],
            salary_expectation=70000
        )

        # Create test jobs
        self.job1 = Job.objects.create(
            title='Django Developer',
            required_skills=['Python', 'Django'],
            salary=65000
        )
        self.job2 = Job.objects.create(
            title='Java Developer',
            required_skills=['Java', 'Spring'],
            salary=75000
        )

    def test_job_matching(self):
        # Test job matching algorithm
        matches_user1 = match_jobs(self.user1)
        matches_user2 = match_jobs(self.user2)

        self.assertIn(self.job1, matches_user1)
        self.assertIn(self.job2, matches_user2)

    def test_no_match(self):
        # Test when there are no matching jobs
        user3 = UserProfile.objects.create(
            username='testuser3',
            skills=['C++'],
            salary_expectation=50000
        )
        matches_user3 = match_jobs(user3)

        self.assertEqual(matches_user3, [])
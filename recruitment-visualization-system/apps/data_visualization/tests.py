from django.test import TestCase
from .models import YourModel  # Replace with your actual model
from .views import YourView  # Replace with your actual view
from django.urls import reverse

class DataVisualizationTests(TestCase):

    def setUp(self):
        # Set up any necessary test data here
        self.model_instance = YourModel.objects.create(field1='value1', field2='value2')  # Adjust fields as necessary

    def test_model_creation(self):
        """Test that the model instance is created correctly."""
        self.assertEqual(self.model_instance.field1, 'value1')
        self.assertEqual(self.model_instance.field2, 'value2')

    def test_view_status_code(self):
        """Test that the view returns a 200 status code."""
        response = self.client.get(reverse('your_view_name'))  # Replace with your actual view name
        self.assertEqual(response.status_code, 200)

    def test_view_template_used(self):
        """Test that the correct template is used for the view."""
        response = self.client.get(reverse('your_view_name'))  # Replace with your actual view name
        self.assertTemplateUsed(response, 'data_visualization/dashboard.html')  # Adjust template name as necessary

    def tearDown(self):
        # Clean up any necessary test data here
        self.model_instance.delete()
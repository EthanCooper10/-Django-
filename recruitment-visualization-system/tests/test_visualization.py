from django.test import TestCase
from apps.data_visualization.charts import generate_chart_data

class VisualizationTests(TestCase):
    def setUp(self):
        # Set up any necessary data for the tests
        self.test_data = [
            {'label': 'Job A', 'value': 10},
            {'label': 'Job B', 'value': 20},
            {'label': 'Job C', 'value': 30},
        ]

    def test_generate_chart_data(self):
        # Test the chart data generation function
        expected_output = {
            'labels': ['Job A', 'Job B', 'Job C'],
            'data': [10, 20, 30]
        }
        result = generate_chart_data(self.test_data)
        self.assertEqual(result, expected_output)

    def test_empty_chart_data(self):
        # Test the chart data generation with empty input
        result = generate_chart_data([])
        self.assertEqual(result, {'labels': [], 'data': []})

    def test_invalid_chart_data(self):
        # Test the chart data generation with invalid input
        with self.assertRaises(TypeError):
            generate_chart_data(None)
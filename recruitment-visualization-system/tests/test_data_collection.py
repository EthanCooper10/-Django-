from django.test import TestCase
from apps.data_collection.models import DataCollection
from apps.data_collection.parsers import DataParser

class DataCollectionTestCase(TestCase):
    def setUp(self):
        # Set up initial data for the tests
        self.data_collection = DataCollection.objects.create(
            source='Test Source',
            data='{"key": "value"}'
        )

    def test_data_collection_creation(self):
        # Test if the data collection object is created successfully
        self.assertEqual(self.data_collection.source, 'Test Source')
        self.assertEqual(self.data_collection.data, '{"key": "value"}')

    def test_data_parser_functionality(self):
        # Test the data parser functionality
        parser = DataParser()
        parsed_data = parser.parse(self.data_collection.data)
        self.assertEqual(parsed_data, {'key': 'value'})

    def test_invalid_data_collection(self):
        # Test handling of invalid data
        with self.assertRaises(ValueError):
            DataCollection.objects.create(
                source='Invalid Source',
                data='invalid json'
            )
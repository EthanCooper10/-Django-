from django.test import TestCase
from .models import DataCollection

class DataCollectionTests(TestCase):

    def setUp(self):
        # Set up test data
        self.data = DataCollection.objects.create(
            field1='Test Data 1',
            field2='Test Data 2'
        )

    def test_data_creation(self):
        # Test if data is created successfully
        self.assertEqual(self.data.field1, 'Test Data 1')
        self.assertEqual(self.data.field2, 'Test Data 2')

    def test_data_retrieval(self):
        # Test if data can be retrieved
        data = DataCollection.objects.get(id=self.data.id)
        self.assertEqual(data.field1, 'Test Data 1')

    def test_data_update(self):
        # Test if data can be updated
        self.data.field1 = 'Updated Data'
        self.data.save()
        updated_data = DataCollection.objects.get(id=self.data.id)
        self.assertEqual(updated_data.field1, 'Updated Data')

    def test_data_deletion(self):
        # Test if data can be deleted
        self.data.delete()
        with self.assertRaises(DataCollection.DoesNotExist):
            DataCollection.objects.get(id=self.data.id)
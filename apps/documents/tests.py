from django.test import TestCase
from .views import format_nepali_date_to_words

class NepaliDateHelperTestCase(TestCase):
    def test_nepali_date_conversion(self):
        # Test basic English digits date conversion
        self.assertEqual(
            format_nepali_date_to_words("2080-02-15"),
            "२०८० साल जेठ १५ गते"
        )
        
        # Test Nepali digits date conversion
        self.assertEqual(
            format_nepali_date_to_words("२०८३-०२-०६"),
            "२०८३ साल जेठ ६ गते"
        )
        
        # Test leading zero stripping for day
        self.assertEqual(
            format_nepali_date_to_words("2081-01-09"),
            "२०८१ साल वैशाख ९ गते"
        )
        
        # Test already formatted date remains as is
        self.assertEqual(
            format_nepali_date_to_words("२०८० साल जेठ १५ गते"),
            "२०८० साल जेठ १५ गते"
        )

        # Test empty input
        self.assertEqual(format_nepali_date_to_words(""), "")

from django.urls import reverse

class AddressDataViewTestCase(TestCase):
    def test_address_data_endpoint(self):
        url = reverse('address_data')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn('provinces', data)
        self.assertIn('districts', data)
        self.assertIn('local_levels', data)
        self.assertTrue(len(data['provinces']) > 0)
        self.assertTrue(len(data['districts']) > 0)
        self.assertTrue(len(data['local_levels']) > 0)

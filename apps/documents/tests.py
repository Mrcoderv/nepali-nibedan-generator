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

from unittest.mock import patch
from .models import DocumentSubmission

class AIGeneratorTestCase(TestCase):
    def test_ai_generator_page_get(self):
        url = reverse('ai_generator')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "एआई निवेदन लेखक")

    @patch('apps.documents.views.generate_document_content')
    def test_ai_generator_post_success(self, mock_generate):
        mock_generate.return_value = "<div><p>यो एआई द्वारा सिर्जना गरिएको निवेदन हो।</p></div>"
        
        url = reverse('ai_generator')
        payload = {
            'doc_type': 'सहकारी खाता बन्द गर्ने',
            'prompt': 'मेरो खाता बन्द गरिपाउँ',
            'user_details': 'नाम: राम बहादुर'
        }
        response = self.client.post(url, data=payload)
        
        # Verify it redirects to preview_document for the new submission
        self.assertEqual(response.status_code, 302)
        submission = DocumentSubmission.objects.latest('id')
        self.assertRedirects(response, reverse('preview_document', args=[submission.id]))
        self.assertIsNone(submission.template)
        self.assertEqual(submission.custom_title, 'सहकारी खाता बन्द गर्ने')
        self.assertEqual(submission.custom_body, "<div><p>यो एआई द्वारा सिर्जना गरिएको निवेदन हो।</p></div>")

    def test_preview_custom_document(self):
        # Create a template-less submission
        submission = DocumentSubmission.objects.create(
            template=None,
            custom_title="परीक्षण निवेदन",
            custom_body="<div>परीक्षण सामग्री</div>"
        )
        url = reverse('preview_document', args=[submission.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "परीक्षण सामग्री")

import json
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse
from .models import StudentRecord


class DashboardTests(TestCase):
    def setUp(self):
        self.row = {'student_id': 'S1', 'name': 'Asha', 'subject': 'Python', 'study_hours': 4, 'score': 80, 'recorded_on': '2026-01-10'}

    def upload(self, data):
        file = SimpleUploadedFile('data.json', json.dumps(data).encode(), content_type='application/json')
        return self.client.post(reverse('import_json'), {'file': file}, follow=True)

    def test_import_export_and_chart(self):
        response = self.upload([self.row])
        self.assertContains(response, 'Imported 1 records')
        self.assertContains(response, 'data:image/png;base64,')
        self.assertEqual(self.client.get(reverse('export_json')).json()[0]['student_id'], 'S1')

    def test_invalid_import_rolls_back(self):
        bad = {**self.row, 'student_id': 'bad id'}
        response = self.upload([self.row, bad])
        self.assertContains(response, 'Import failed')
        self.assertEqual(StudentRecord.objects.count(), 0)

    def test_create_edit_delete(self):
        self.assertEqual(self.client.post(reverse('record_create'), self.row).status_code, 302)
        record = StudentRecord.objects.get()
        self.client.post(reverse('record_edit', args=[record.pk]), {**self.row, 'score': 90})
        record.refresh_from_db()
        self.assertEqual(record.score, 90)
        self.assertEqual(self.client.get(reverse('record_delete', args=[record.pk])).status_code, 405)
        self.client.post(reverse('record_delete', args=[record.pk]))
        self.assertFalse(StudentRecord.objects.exists())

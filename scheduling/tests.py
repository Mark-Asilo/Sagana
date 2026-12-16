from django.test import TestCase


class ItemActionViewTests(TestCase):
    def test_item_action_displays_both_url_parameters(self):
        response = self.client.get('/items/42/irrigate/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Item number 42, action irrigate')

    def test_item_detail_route_remains_available(self):
        response = self.client.get('/items/42/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Item number 42')

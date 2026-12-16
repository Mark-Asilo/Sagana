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


class IrrigationScheduleViewTests(TestCase):
    def test_schedule_page_describes_sagana_scheduling(self):
        response = self.client.get('/schedule/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Irrigation schedule')
        self.assertContains(response, 'weather forecast and available energy')


class WeatherForecastViewTests(TestCase):
    def test_weather_page_reports_forecast_data_is_not_connected(self):
        response = self.client.get('/weather/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Weather forecast')
        self.assertContains(response, 'live weather data is not connected yet')

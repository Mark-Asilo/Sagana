"""Shows the SAGANA schedules as a web page. Local practice only.

Run:   python3 web_practice.py runserver
Open:  http://127.0.0.1:8000
"""
import sys

from django.conf import settings

settings.configure(
    DEBUG=True,
    SECRET_KEY="local-practice-only",
    ALLOWED_HOSTS=["127.0.0.1", "localhost"],
    ROOT_URLCONF=__name__,
    TEMPLATES=[{"BACKEND": "django.template.backends.django.DjangoTemplates"}],
)

from django.core.management import execute_from_command_line
from django.http import HttpResponse
from django.template import engines
from django.urls import path

from models_practice import filter_schedules, schedules

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SAGANA Irrigation Schedules</title>
<style>
  body { font-family: system-ui, sans-serif; max-width: 960px; margin: 2rem auto; padding: 0 1rem; color: #1f2933; }
  form { display: flex; flex-wrap: wrap; gap: 1rem; align-items: end; margin: 1.5rem 0; }
  label { display: grid; gap: .25rem; font-size: .9rem; }
  input, select, button { font: inherit; padding: .4rem .6rem; }
  .table { overflow-x: auto; }
  table { border-collapse: collapse; width: 100%; }
  th, td { text-align: left; padding: .6rem; border-bottom: 1px solid #d5dbe1; white-space: nowrap; }
  th { background: #eef5ee; }
  .yes { color: #1b6e35; } .no { color: #b3261e; }
</style>
</head>
<body>
<h1>SAGANA Irrigation Schedules</h1>
<form>
  <label>Farmer <input name="farmer" value="{{ farmer }}"></label>
  <label>Zone
    <select name="zone">
      <option value="">All zones</option>
      {% for z in zones %}<option{% if z == zone %} selected{% endif %}>{{ z }}</option>{% endfor %}
    </select>
  </label>
  <label>Status
    <select name="status">
      <option value="">All</option>
      <option value="approved"{% if status == "approved" %} selected{% endif %}>Approved</option>
      <option value="refused"{% if status == "refused" %} selected{% endif %}>Not approved</option>
    </select>
  </label>
  <button>Filter</button>
  <a href="/">Clear</a>
</form>
<p>{{ matches|length }} schedule{{ matches|length|pluralize }} found</p>
<div class="table"><table>
  <tr><th>Farmer</th><th>Zone</th><th>Crop</th><th>Pump hours</th><th>Energy</th><th>Rain (mm)</th><th>Est. water (m³)</th><th>Status</th></tr>
  {% for s in matches %}
  <tr>
    <td>{{ s.farmer }}</td><td>{{ s.zone }}</td><td>{{ s.crop }}</td><td>{{ s.pump_hours }}</td>
    <td>{{ s.energy_source }}</td><td>{{ s.rain_forecast_mm }}</td><td>{{ s.estimated_water_m3 }}</td>
    <td>{% if s.can_irrigate %}<span class="yes">Approved</span>{% else %}<span class="no">Not approved</span>{% endif %}</td>
  </tr>
  {% empty %}
  <tr><td colspan="8">No schedules match your search.</td></tr>
  {% endfor %}
</table></div>
</body>
</html>"""


def schedule_list(request):
    farmer = request.GET.get("farmer", "").strip()
    zone = request.GET.get("zone", "")
    status = request.GET.get("status", "")

    # Keep a schedule only if it passes every filter that was filled in
    def condition(s):
        return (
            farmer.lower() in s.farmer.lower()
            and (not zone or s.zone == zone)
            and (not status or s.can_irrigate() == (status == "approved"))
        )

    context = {
        "matches": filter_schedules(schedules, condition),
        "zones": sorted({s.zone for s in schedules}),
        "farmer": farmer,
        "zone": zone,
        "status": status,
    }
    return HttpResponse(engines["django"].from_string(PAGE).render(context, request))


urlpatterns = [path("", schedule_list)]

if __name__ == "__main__":
    execute_from_command_line(sys.argv)

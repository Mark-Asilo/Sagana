from django.http import HttpResponse


def home(request):
    return HttpResponse(
        "SAGANA Scheduling - tells farmers when to irrigate and when to run "
        "their pumps, based on the weather forecast and the energy available."
    )


def about(request):
    return HttpResponse(
        "About SAGANA - scheduling is the core of the app. Sharing, the plot map, "
        "and the dashboard all support it by helping farmers plan irrigation "
        "and pump use around the weather and available energy."
    )


def irrigation_schedule(request):
    return HttpResponse(
        "Irrigation schedule - this page will show irrigation and pump timing "
        "based on the weather forecast and available energy."
    )


def weather_forecast(request):
    return HttpResponse(
        "Weather forecast - live weather data is not connected yet."
    )


def dashboard(request):
    return HttpResponse("Dashboard - overview of plots, irrigation, and energy use.")


def detail(request, item_id):
    return HttpResponse(f"Item number {item_id}")

    def energy(request):
    return HttpResponse(
        "Energy availability - shows pump power status and available energy windows."
    )


def contact(request):
    return HttpResponse(
        "Contact SAGANA - reach out to the team for support and inquiries."
    )


def pump_sharing(request):
    return HttpResponse(
        "Pump sharing - allows verified neighbors in Barangay Claudio Salgado "
        "to offer and reserve unused pump time."
    )
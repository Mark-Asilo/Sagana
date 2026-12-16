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
def detail(request, item_id):
    return HttpResponse(f"Item number {item_id}")

def contact(request):
    members = [
        ("Asilo, Mark Daniel O.", "mmdasilo@tip.edu.ph"),
        ("Crisologo, Angellana P.", "macrisologo@tip.edu.ph"),
        ("Ruzgal, Francis Aaron R.", "mfaruzgal@tip.edu.ph"),
        ("Siochi, One Khyle V.", "moksiochi@tip.edu.ph"),
        ("Su, Alfred G.", "masu@tip.edu.ph"),
        ("Tania, Justin Jeremy C.", "mjjtania@tip.edu.ph"),
    ]
    items = "".join(f"<li>{name} - {email}</li>" for name, email in members)
    return HttpResponse(
        f"<h1>Contact SAGANA</h1><p>CIT 511-IT32S3 project group:</p><ul>{items}</ul>"
    )
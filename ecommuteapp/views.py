from django.shortcuts import render
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

# Create your views here.
def index(request):
    return render(request,'index.html')

def maps(request):
    return render(request,'maps.html')

def service_providers(request):
    return render(request,'service_providers.html')

def make_a_trip(request):
    return render(request,'make_a_trip.html')


@csrf_exempt
def chatbot(request):
    if request.method == "POST":
        data = json.loads(request.body)
        user_message = data.get("message")

        # Simple AI logic (you can upgrade later)
        reply = get_ai_response(user_message)

        return JsonResponse({"reply": reply})


def get_ai_response(message):
    message = message.lower()

    if "fare" in message:
        return "Fares depend on distance and provider. Try entering your destination above 😊"
    elif "route" in message:
        return "Tell me your destination and I’ll suggest the best route!"
    elif "uber" in message:
        return "Uber, Bolt, and Little are great for convenience but more expensive."
    elif "bus" in message:
        return "Super Metro and Double M are reliable bus options in Nairobi."
    else:
        return "I can help you find routes, fares, and transport options in Nairobi 🚍"



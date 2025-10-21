from django.shortcuts import render
from django.http import JsonResponse
from dotenv import load_dotenv
from google import genai
from .models import AppUser
from django.contrib.auth.hashers import make_password, check_password
from django.views.decorators.csrf import csrf_exempt
import os
from pathlib import Path

# Load .env file
load_dotenv()
BASE_DIR = Path(__file__).resolve().parent.parent

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Create your views here.
def home(request):
    return render(request, 'home.html')

def loginPage(request):
    return render(request, 'login.html')

def signupPage(request):
    return render(request, 'signup.html')

def ai_prompt(request):
    prompt = request.GET.get("prompt", "")
    if not prompt:
        return JsonResponse({"error": "No prompt provided"}, status=400)

    client = genai.Client(api_key=GEMINI_API_KEY)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    return JsonResponse({"answer": response.text})

@csrf_exempt
def signupAPI(request):
 
    fullname = request.POST.get("fullname", "").strip()
    email = request.POST.get("email", "").strip().lower()
    password = request.POST.get("password", "")

    print  ("Received signup data:", fullname, email)

    if AppUser.objects.filter(email=email).exists():
        return JsonResponse({"error": "Email already registered"}, status=400)

    hashed_pw = make_password(password)
    user = AppUser.objects.create(fullname=fullname, email=email, password=hashed_pw)
    print("User created:", user)

    return JsonResponse({"success": True, "message": "User registered successfully!"})

def loginAPI(request):
    if request.method != "POST":
        return JsonResponse({"error": "Invalid method"}, status=405)

    email = request.POST.get("email", "").strip().lower()
    password = request.POST.get("password", "")

    try:
        user = AppUser.objects.get(email=email)
    except AppUser.DoesNotExist:
        return JsonResponse({"error": "User not found"}, status=404)

    if check_password(password, user.password):
        return JsonResponse({"success": True, "message": "Login successful"})
    else:
        return JsonResponse({"error": "Invalid credentials"}, status=400)
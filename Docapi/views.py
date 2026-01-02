from django.shortcuts import render,redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import  login,authenticate,logout
from .models import Document
from .utlis import extract_text
from .ai_local import summarize_text



# Create your views here.
def sign_up(request):
    if request.method =="POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
        if (password != password2):
            messages.error(request, "Password does not Match")
        elif User.objects.filter(username = username).exists():
            messages.error(request, "Username already exists")
        else:
            User.objects.create_user(username = username , password=password)
            messages.success(request,"Account created Successfully")
            return redirect('login')

    return render(request,'signup.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request,username= username,password = password)
        if user:
            login(request,user)
            return redirect('home')
        else:
            messages.error(request,"username or password is invalid")

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    messages.success(request,"Loged Out Successfully")
    return redirect('login')

import docx
import pdfplumber

def extract_text(file):
    ext = file.name.split('.')[-1].lower()
    text = ""
    
    if ext == "pdf":
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                text += page.extract_text() + "\n"
    elif ext in ["docx"]:
        doc = docx.Document(file)
        for para in doc.paragraphs:
            text += para.text + "\n"
    elif ext == "txt":
        text = file.read().decode('utf-8')
    else:
        text = ""
    
    return text

# Docapi/views.py
from django.shortcuts import render
from .ai_local import summarize_text
from PyPDF2 import PdfReader

def home(request):
    summary = None

    if request.method == "POST":
        uploaded_file = request.FILES.get("document")

        if uploaded_file:
            text = ""

            # PDF handling
            if uploaded_file.name.endswith(".pdf"):
                reader = PdfReader(uploaded_file)
                for page in reader.pages:
                    text += page.extract_text() or ""
            

            # TXT handling
            elif uploaded_file.name.endswith(".txt"):
                text = uploaded_file.read().decode("utf-8")

            # Safety check
            if text.strip():
                summary = summarize_text(text[:3000])  # limit text size
                messages.success(request, "Document summarized successfully")
            else:
                summary = "No readable text found in the document."
            
            print("TEXT LENGTH:", len(text))
            print("SUMMARY:", summary)

            

    return render(request, "home.html", {"summary": summary})









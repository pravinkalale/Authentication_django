from django.shortcuts import render, HttpResponse,redirect
from django.contrib.auth.models import User
from django.contrib import messages

from django.contrib.auth import authenticate, login , logout
from django.contrib.auth.decorators import login_required

# Create your views here.

def home(request):
    return HttpResponse("this is Authentication")

def reg(request):
    return render(request, "reg.html")

def profilesave(request):
    if request.method=="POST":
        fn=request.POST.get("first_name", "").strip()
        ln=request.POST.get("last_name", "").strip()
        email=request.POST.get("username", "").strip().lower()
        ps=request.POST.get("password", "")
        
        if not fn or not ln or not email or not ps:
            return HttpResponse("All fields are required")
        
        if User.objects.filter(username=email).exists():
            return HttpResponse("Email already registered")
        
        if len(ps) < 8:
            return HttpResponse("Password must contain at least 8 characters")
        
        User.objects.create_user(first_name=fn,last_name=ln,username=email,password=ps)
        # u1.set_password(ps)
        
        
        return HttpResponse("Registered successfully")
    else:
        return redirect("reg")
        
        
def signin(request):
    return render(request, "signin.html")

def signcheck(request):
    if request.method=="POST":
            email=request.POST["username"]
            ps=request.POST["password"]

            data = authenticate(username=email, password=ps)
            
            if data:
                login(request,data)    #session start
                return redirect("dashboard")
            else:
                return HttpResponse("Login failed")
    else:
        return HttpResponse("error")
    
    
def signout(request):
    logout(request)
    return HttpResponse("Logout Successfully")
            
        
def reset(request):
    return render(request, "reset.html")

def reset_pass(request):
    if request.method=="POST":
        us=request.POST.get("username", "").strip().lower()
        op=request.POST.get("old_password", "")
        np=request.POST.get("new_password", "")
        
        if not us or not op or not np:
            return HttpResponse("All fields are required")
        
        data=authenticate(username=us, password=op)

        if data:
            if len(np) < 8:
                return HttpResponse("Password must contain at least 8 characters")
            data.set_password(np)
            data.save()
            
            return HttpResponse("Password Reset Successfully")
        else:
            return HttpResponse("Old password is incorrect")
    return redirect("reset")
        
@login_required
def dashboard(request):
    return render(request, "dashboard.html")
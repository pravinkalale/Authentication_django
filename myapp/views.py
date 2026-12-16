from django.shortcuts import render, HttpResponse
from django.contrib.auth.models import User

from django.contrib.auth import authenticate, login , logout

# Create your views here.

def home(request):
    return HttpResponse("this is Authentication")

def reg(request):
    return render(request, "reg.html")

def profilesave(request):
    if request.method=="POST":
        fn=request.POST["first_name"]
        ln=request.POST["last_name"]
        email=request.POST["username"]
        ps=request.POST["password"]
        
        u1=User.objects.create_user(first_name=fn,last_name=ln,username=email,password=ps)
        # u1.set_password(ps)
        u1.save()
        
        return HttpResponse("Registered successfully")
    else:
        return HttpResponse("Error")
        
        
def signin(request):
    return render(request, "signin.html")

def signcheck(request):
    if request.method=="POST":
            email=request.POST["username"]
            ps=request.POST["password"]

            data = authenticate(username=email, password=ps)
            
            if data:
                login(request,data)    #session start
                return HttpResponse("Login successfully")
            else:
                return HttpResponse("Login failed")
    else:
        return HttpResponse("error")
    
    
def signout(request):
    logout(request)
    return HttpResponse("Logout Successfully")
            
        
    
from django.contrib import admin
from django.urls import path
from .import views 

urlpatterns = [
    path('',views.home),
    path('reg',views.reg),
    path('profilesave',views.profilesave),
    path("signin",views.signin),
    path("signcheck",views.signcheck),
]

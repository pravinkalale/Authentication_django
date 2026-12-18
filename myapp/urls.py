from django.contrib import admin
from django.urls import path
from .import views 

urlpatterns = [
    path('',views.home, name="home"),
    path('reg',views.reg, name="reg"),
    path('profilesave',views.profilesave, name="profilesave"),
    path("signin",views.signin, name="signin"),
    path("signcheck",views.signcheck, name="signcheck"),
    path("signout/", views.signout, name="signout"),
    path("reset", views.reset, name="reset"),
    path("reset_pass", views.reset_pass, name="reset_pass"),
    path("dashboard/", views.dashboard, name="dashboard"),
]

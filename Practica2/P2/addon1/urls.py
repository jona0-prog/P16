form django.urls import path
forom . import views 

urlpatterns =[
    path("", views.home, name="addon1_home")
]
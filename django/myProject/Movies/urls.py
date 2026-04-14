from django.urls import path
from . import views

urlpatterns = [
    path("mymovie", views.index, name="index")
]

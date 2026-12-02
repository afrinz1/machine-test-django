from django.urls import path
from . import views

urlpatterns = [
    path('students/', views.StudentlistCreateApiView.as_view()),
    path('students/<int:id>/', views.StudentRetrieveUpdateDestroyAPIView.as_view())
]

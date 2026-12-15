from django.urls import path
from .views import StudentListCreateView, StudentDetailsView

urlpatterns = [
    path('student/', StudentListCreateView.as_view()),
    path('student/<int:pk>/', StudentDetailsView.as_view()),
]
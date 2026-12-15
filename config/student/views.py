from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Student
from .serializer import StudentSerializer
from rest_framework.permissions import IsAuthenticated

class StudentListCreateView(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    permission_classes=[IsAuthenticated]

class StudentDetailsView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    permission_classes=[IsAuthenticated]
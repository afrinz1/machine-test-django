from django.shortcuts import render
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView
from .serialization import StudentSerialzier
from . models import Student

from rest_framework_simplejwt.authentication import JWTAuthentication
from authentication.permissions import IsAdmin

# Create your views here.

class StudentlistCreateApiView(ListCreateAPIView):

    serializer_class = StudentSerialzier
    queryset = Student.objects.all()


class StudentRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAdmin]

    lookup_field = 'id'
    queryset = Student.objects.all()

    serializer_class = StudentSerialzier

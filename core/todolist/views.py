from rest_framework import viewsets, generics
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User

from .models import Task
from .serializer import TaskSerializer, RegisterSerializer


class TaskViewSet(viewsets.ModelViewSet):
	queryset = Task.objects.all()
	serializer_class = TaskSerializer


class RegisterView(generics.CreateAPIView):
	queryset = User.objects.all()
	serializer_class = RegisterSerializer










from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status

from .models import Task
from .serializer import TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):
	queryset = Task.objects.all()
	serializer_class = TaskSerializer










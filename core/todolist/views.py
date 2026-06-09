from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.parsers import FormParser, MultiPartParser, JSONParser

from .models import Task
from .serializer import TaskSerializer


class TaskList(APIView):
	# 1. Указываем парсеры, чтобы активировать поддержку форм (FormParser на первом месте!)
	parser_classes = [FormParser, MultiPartParser, JSONParser]

	# 2. Указываем класс сериализатора, чтобы Browsable API смог сгенерировать HTML-инпуты
	serializer_class = TaskSerializer

	def get(self, request):
		tasks = Task.objects.all()
		serializer = TaskSerializer(tasks, many=True)
		return Response(serializer.data)

	def post(self, request):
		serializer = TaskSerializer(data=request.data)
		if serializer.is_valid():
			serializer.save() # Сохраняем в БД
			return Response(serializer.data, status=status.HTTP_201_CREATED)
		return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TaskDetail(APIView):
	def get(self, request, pk):
		task = Task.objects.get(pk=pk)
		serializer = TaskSerializer(task)
		return Response(serializer.data)

	def put(self, request, pk):
		task = Task.objects.get(pk=pk)
		serializer = TaskSerializer(task, data=request.data)
		if serializer.is_valid():
			serializer.save()
			return Response(serializer.data)
		return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

	def delete(self, request, pk):
		task = Task.objects.get(pk=pk)
		task.delete()
		return Response(status=status.HTTP_204_NO_CONTENT)










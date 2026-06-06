from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
	name = models.CharField(max_length=50)

# task.user # Кто создал эту задачу
# user.tasks # Какие задачи есть у этого пользователя

# task.category # Узнать категорию задачи
# category.tasks # Узнать каким задач указана данная категория

class Task(models.Model):
	title = models.CharField(max_length=100)
	description = models.TextField()
	is_done = models.BooleanField(default=False)
	created_at = models.DateTimeField(auto_now_add=True)

	user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
	category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='tasks')











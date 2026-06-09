from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
	name = models.CharField(max_length=50)

	def __str__(self):
		return f'{self.name}'


class Task(models.Model):
	title = models.CharField(max_length=100)
	description = models.TextField()
	is_done = models.BooleanField(default=False)
	created_at = models.DateTimeField(auto_now_add=True)

	user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
	category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='tasks')











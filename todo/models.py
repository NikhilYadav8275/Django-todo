from django.db import models

class Task(models.Model):
    task_name = models.CharField(max_length=50)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField (auto_now_add=True)
    
    def __str__(self):
       return self.task_name

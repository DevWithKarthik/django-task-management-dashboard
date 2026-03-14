from django.db import models

# Create your models here.
class Tasks(models.Model):
    task_heading = models.CharField(max_length=200)
    tasks = models.CharField(max_length=600)
    
    def __str__(self):
        return self.task_heading
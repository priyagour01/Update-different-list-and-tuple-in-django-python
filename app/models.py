from django.db import models

# Create your models here.

class Task(models.Model):
    STATUS_CHOICES = (
        ('P', 'Pending'),
        ('c', 'Completed'),
    )

    title = models.CharField(max_length=100)
    status = models.CharField(max_length=1, choices=STATUS_CHOICES, default='p')

    class Meta:
        db_table = "Task"

    def __str__(self):
        return self.title    
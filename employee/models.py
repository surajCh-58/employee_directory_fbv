from django.db import models

# Create your models here.
class employee_db(models.Model):
    name=models.CharField(max_length=100)
    department=models.CharField(max_length=100)
    salary=models.IntegerField()

    def __str__(self):
        return self.name
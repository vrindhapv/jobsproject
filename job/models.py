from django.db import models

class Job(models.Model):

    title=models.CharField(max_length=200)

    location=models.CharField(max_length=200)

    salary=models.PositiveIntegerField()

    experience=models.IntegerField()

    company=models.CharField(max_length=200)

    

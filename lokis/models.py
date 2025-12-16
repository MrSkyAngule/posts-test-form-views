from django.db import models

class Koli(models.Model):
    name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

class doca(models.Model):
    docfile = models.FileField(upload_to='documents/%y/%m/%d')
    uploaded = models.DateTimeField(auto_now_add=True)
    description = models.TextField(blank=True)
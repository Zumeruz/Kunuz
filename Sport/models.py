from django.db import models

class Asosiy(models.Model):
    name=models.CharField(max_length=200)
    text=models.TextField(blank=False)
    img=models.ImageField(upload_to='Kunuz/filess')
    def __str__(self):
        return self.name

class Boshqalar(models.Model):
    name=models.CharField(max_length=200)
    text=models.TextField(blank=False)
    img=models.ImageField(upload_to='Kunuz/filess')
    def __str__(self):
        return self.name

from django.db import models

class Contact(models.Model):
    ism = models.CharField()
    email = models.CharField()
    subject = models.CharField()
    message = models.CharField()


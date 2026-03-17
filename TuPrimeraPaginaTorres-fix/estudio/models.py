from django.db import models


class Abogado(models.Model):
    nombre = models.CharField(max_length=40)
    apellido = models.CharField(max_length=40)
    especialidad = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.apellido}, {self.nombre}"


class Cliente(models.Model):
    nombre = models.CharField(max_length=40)
    apellido = models.CharField(max_length=40)
    dni = models.IntegerField()
    email = models.EmailField()

    def __str__(self):
        return f"{self.apellido}, {self.nombre}"


class Juicio(models.Model):
    expediente = models.CharField(max_length=20)
    fuero = models.CharField(max_length=40)

    def __str__(self):
        return f"{self.expediente} - {self.fuero}"
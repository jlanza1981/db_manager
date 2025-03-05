from django.db import models

from infrastructure.models.baseModel import Modelo

class NivelesAcademicos(Modelo):
    nombre = models.CharField(max_length=100)
    value_anterior = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'niveles_academicos'
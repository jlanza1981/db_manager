from django.db import models

from infrastructure.models.baseModel import Modelo


class TiposUsuarios(Modelo):
    id = models.CharField(max_length=3, primary_key=True)
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'tipos_usuarios'
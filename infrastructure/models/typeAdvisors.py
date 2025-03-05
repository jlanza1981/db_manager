from django.db import models

from infrastructure.models.baseModel import Modelo


class TipoAsesores(Modelo):
    tipo = models.CharField(max_length=100)

    class Meta:
        db_table = 'tipo_asesores'
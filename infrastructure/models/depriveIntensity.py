from django.db import models

from infrastructure.models.baseModel import Modelo
from infrastructure.models.intensity import Intensidad


class IntensidadPrelacion(Modelo):
    intensidad = models.ForeignKey(
        Intensidad, related_name='intensidad', on_delete=models.PROTECT)
    prelado_por = models.ForeignKey(
        Intensidad, related_name='prelado_por', on_delete=models.PROTECT)

    class Meta:
        db_table = 'intensidad_prelacion'
        get_latest_by = 'id'
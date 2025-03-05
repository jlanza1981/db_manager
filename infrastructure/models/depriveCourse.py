from django.db import models

from infrastructure.models.baseModel import Modelo
from infrastructure.models.courses import Cursos

class CursoPrelacion(Modelo):
    curso = models.ForeignKey(
        Cursos, related_name='curso', on_delete=models.PROTECT)
    prelado_por = models.ForeignKey(
        Cursos, related_name='prelado_por', on_delete=models.PROTECT)

    class Meta:
        db_table = 'curso_prelacion'
from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.countries import Paises
from infrastructure.models.coursePrice import CursoPrecio


class Curso_precio_paises(Modelo):
    curso_precio = models.ForeignKey(
        CursoPrecio, null=True, blank=True, on_delete=models.CASCADE)
    pais = models.ForeignKey(Paises, on_delete=models.CASCADE)

    class Meta:
        db_table = 'precios_paises'
        verbose_name = _('Precio por curso y pais')
        verbose_name_plural = _('Precios por cursos y paises')
        get_latest_by = 'id'
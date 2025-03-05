from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.intensityCoursesHeadquarters import  CursosSedesIntensidad


class CursoPrecio(Modelo):
    semana1 = models.IntegerField(
        default=True, null=True, verbose_name=_('Semana 1'))
    semana2 = models.CharField(
        max_length=2, default=True, null=True, verbose_name=_('Semana 2'))
    monto_lc = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name=_('Monto Total LC'))
    monto_inst = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name=_('Monto Total'))
    descuento_lc = models.IntegerField(
        default=0, null=True, verbose_name=_('Descuento LC en porcentaje'))
    descuento_lc_fijo = models.IntegerField(
        default=0, null=True, verbose_name=_('Descuento LC en monto'))
    curso_sede_intensidad = models.ForeignKey(
        CursosSedesIntensidad, null=True, blank=True,on_delete=models.CASCADE)

    class Meta:
        db_table = 'cursos_precio'
        verbose_name = _('Precio por curso')
        verbose_name_plural = _('Precios por cursos')
        get_latest_by = 'id'
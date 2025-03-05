from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.countries import Paises


class Webinar(Modelo):
    nombre = models.CharField(
        max_length=100, null=False, blank=False, default='', verbose_name=_('Nombre'))
    pais = models.ForeignKey(
        Paises,
        null=True,
        blank=False,
        default=None,
        on_delete=models.PROTECT,
        verbose_name=_('Pais'))
    fecha = models.DateField(
        null=True, blank=True, verbose_name=_('Fecha'))
    hora = models.CharField(
        max_length=40, null=False, blank=False, default='', verbose_name=_('Hora'))
    codigo = models.CharField(max_length=100, null=True, blank=False)

    class Meta:
        db_table = 'webinar'
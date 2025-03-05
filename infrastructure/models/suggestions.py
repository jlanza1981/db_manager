from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.citys import Ciudades
from infrastructure.models.countries import Paises


class Sugerencias(Modelo):
    nombre = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Nombre'))
    apellido = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Apellido'))
    telefono = models.CharField(
        max_length=20,
        null=False,
        blank=False,
        verbose_name=_('Numero de Teléfono'))
    email = models.EmailField(
        max_length=80,
        null=False,
        blank=False,
        db_index=True,
        verbose_name=_('Correo Electronico'))
    direccion = models.TextField(
        null=False, blank=False, verbose_name=_('Dirección'))
    pais = models.ForeignKey(
        Paises, null=False, blank=False, on_delete=models.PROTECT)
    ciudad = models.ForeignKey(Ciudades, on_delete=models.CASCADE)
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción'))
    respondido = models.BooleanField(
        blank=True, default=False, verbose_name=_('Respondido'))

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'sugerencias'
        verbose_name = _('Sugerencia')
        verbose_name_plural = _('Sugerencias')
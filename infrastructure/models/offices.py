from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.citys import Ciudades
from infrastructure.models.countries import Paises
from infrastructure.models.multimedia import Multimedia


class Oficinas(Modelo):
    nombre = models.CharField(
        max_length=100,
        null=False,
        blank=False,
        verbose_name=_('Nombre de la Oficina'))
    pais = models.ForeignKey(
        Paises,
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        verbose_name=_('Pais'))
    ciudad = models.ForeignKey(
        Ciudades, on_delete=models.CASCADE, verbose_name=_('Ciudad'))
    email = models.EmailField(
        max_length=80,
        null=True,
        blank=True,
        db_index=True,
        unique=True,
        verbose_name=_('Correo Electronico'))
    socio = models.BooleanField(
        blank=True, default=False, verbose_name=_('Socio'))
    direccion = models.TextField(
        max_length=250, null=True, blank=True, verbose_name=_('Dirección'))
    iframe_ubicacion = models.URLField(
        max_length=300,
        null=False,
        blank=False,
        verbose_name=_('Link Google Maps Embed'))
    multimedia = models.ManyToManyField(Multimedia)
    logo = models.ForeignKey(
        Multimedia,
        null=True,
        related_name='oficinas_logo',
        verbose_name=_('logo'),on_delete=models.SET_NULL)

    def __str__(self):
        return self.nombre + ' / ' + self.ciudad.ciudad + ' / ' + self.pais.pais

    class Meta:
        db_table = 'oficinas'
        verbose_name = _('Oficina')
        verbose_name_plural = _('Oficinas')
        unique_together = ('pais', 'ciudad', 'direccion')
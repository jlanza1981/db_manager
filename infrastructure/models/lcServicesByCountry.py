from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.countries import Paises
from infrastructure.models.multimedia import Multimedia
from infrastructure.models.servicesLC import ServiciosLC


class ServiciosLcPais(Modelo):

    pais = models.ManyToManyField(Paises)
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción'))
    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        null=False,
        blank=False,
        verbose_name=_('Costo del Servicio (Dólares Canadienses)'))
    posicion = models.PositiveIntegerField(
        null=False, blank=False, default=1, verbose_name=_('Posición'))
    publicado = models.BooleanField(
        null=False, blank=False, default=0, verbose_name=_('Publicado'))
    servicios_lc = models.ForeignKey(
        ServiciosLC, blank=False, verbose_name=_('Tipo de Servicio'),on_delete=models.PROTECT)
    multimedia = models.ManyToManyField(Multimedia)
    posee_planes = models.BooleanField(
        null=False, blank=False, default=False, verbose_name=_('Posee Planes'))
    url_video = models.URLField(
        max_length=300,
        null=True,
        blank=True,
        default="",
        verbose_name=_('URL del video de youtube'))

    class Meta:
        db_table = 'servicios_lc_pais'
        verbose_name = _('Servicios lc por pais')
        verbose_name_plural = _('Servicios lc por paises')
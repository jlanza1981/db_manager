from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.headquarters import Sedes
from infrastructure.models.immovables import Inmuebles
from infrastructure.models.multimedia import Multimedia


class InmueblesInstituciones(Modelo):
    mapa_guia = models.ForeignKey(
        Multimedia,
        related_name='distancia_institucion',
        verbose_name=_('Mapa de Guia'),on_delete=models.PROTECT)
    mapa_metro = models.ForeignKey(
        Multimedia,
        related_name='pasos_llegar',
        verbose_name=_('Mapa del Metro'),on_delete=models.PROTECT)
    pasos_pasos = models.URLField(
        max_length=300,
        null=False,
        blank=False,
        verbose_name=_('Paso a paso para llegar a tu escuela'))
    distancia_aprox = models.TextField(
        max_length=300, verbose_name=_('Distancia Aproximada al Colegio'))
    institucion = models.ForeignKey(Sedes, verbose_name=_('Institución'),on_delete=models.PROTECT)
    alojamiento = models.ForeignKey(Inmuebles, verbose_name=_('alojamientos'),on_delete=models.PROTECT)

    class Meta:
        db_table = 'inmuebles_instituciones'
        verbose_name = _('Inmueble institucion')
        verbose_name_plural = _('Inmuebles Instituciones')
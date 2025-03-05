from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.citys import Ciudades
from infrastructure.models.countries import Paises


class UsuariosEstudainteLandings(Modelo):
    nombre = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Nombre'))
    apellido = models.CharField(
        max_length=100, null=True, blank=True, verbose_name=_('Apellido'))
    email = models.EmailField(
        max_length=80,
        null=False,
        blank=False,
        verbose_name=_('Correo Electronico'))
    pais_origen = models.ForeignKey(
        Paises,
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name='pais_origen_estudiante_landing',
        verbose_name=_('Nacionalidad'))
    ciudad = models.ForeignKey(
        Ciudades,
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        verbose_name=_('Ciudad de Residencia'))
    telefono_movil = models.CharField(
        max_length=20, null=True, blank=True, verbose_name=_('Teléfono Movil'))
    origen = models.CharField(max_length=50, default='Normal')

    class Meta:
        db_table = 'usuario_estudiante_landings'
        verbose_name = _('Estudiante landing')
        verbose_name_plural = _('Estudiantes landings')
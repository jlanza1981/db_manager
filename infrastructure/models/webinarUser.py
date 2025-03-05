from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.countries import Paises
from infrastructure.models.webinar import Webinar


class UsuarioWebinar(Modelo):
    webinar = models.ForeignKey(Webinar, on_delete=models.CASCADE, default=None,null=True)
    nombre = models.CharField(
        max_length=100, null=False, blank=False, default='', verbose_name=_('Nombre'))
    apellido = models.CharField(
        max_length=100, null=True, blank=True, verbose_name=_('Apellido'))
    email = models.EmailField(
        max_length=80,
        null=False,
        blank=False,
        default='',
        verbose_name=_('Correo Electronico'))
    pais_origen = models.ForeignKey(
        Paises,
        null=True,
        blank=False,
        related_name='origen_webinar',
        default=None,
        on_delete=models.PROTECT,
        verbose_name=_('Pais de Origen'))
    nacimiento = models.DateField(
        null=True, blank=True, verbose_name=_('Fecha de Nacimiento'))
    telefono = models.CharField(
        max_length=20, null=True, blank=True, verbose_name=_('Teléfono'))

    class Meta:
        db_table = 'usuario_webinar'
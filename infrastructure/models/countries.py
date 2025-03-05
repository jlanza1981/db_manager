from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.continent import Continente


class Paises(Modelo):
    id = models.CharField(
        max_length=3, primary_key=True, verbose_name=_('Codigo país'))
    pais = models.CharField(
        max_length=60, null=False, blank=False, verbose_name=_('País'))
    country_code = models.CharField(
        max_length=2, null=False, blank=False, verbose_name=_('codigo ISO '))
    country_calling_code = models.CharField(
        max_length=6,
        default='',
        null=False,
        blank=False,
        verbose_name=_('codigo llamada país'))
    por_defecto = models.BooleanField(default=False)
    nombre_moneda = models.CharField(
        max_length=100,
        default='',
        null=False,
        blank=False,
        verbose_name=_('nombre de la moneda país'))
    currency_symbol = models.CharField(
        max_length=6,
        default='',
        null=False,
        blank=False,
        verbose_name=_('simbolo de la moneda país'))
    continente = models.ForeignKey(
        Continente,
        null=True,
        blank=True,
        related_name='paises_por_continente',
        on_delete=models.PROTECT)
    email_contacto = models.CharField(max_length=602, null=True, blank=True, verbose_name=_('Correo de Contacto '))

    def __str__(self):
        return self.pais


    class Meta:
        db_table = 'paises'
        verbose_name = _('Pais')
        verbose_name_plural = _('Paises')
        get_latest_by = 'pais'
        ordering = ('pais', )
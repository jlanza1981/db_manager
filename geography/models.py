from django.db import models
from django.utils.translation import gettext_lazy as _

from core.models import BaseModel

class Continent(BaseModel):
    name = models.CharField(max_length=60, null=False, blank=False, verbose_name=_('Continente'))

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'continentes'
        verbose_name = _('Continente')
        verbose_name_plural = _('Continentes')
        get_latest_by = 'name'
        ordering = ('name',)

class Countries(BaseModel):
    id = models.CharField(max_length=3, primary_key=True, verbose_name=_('Codigo país'))
    pais = models.CharField(max_length=60, null=False, blank=False, verbose_name=_('País'))
    country_code = models.CharField(max_length=2, null=False, blank=False, verbose_name=_('codigo ISO '))
    country_calling_code = models.CharField(max_length=6, default='', null=False, blank=False, verbose_name=_('codigo llamada país'))
    por_defecto = models.BooleanField(default=False)
    nombre_moneda = models.CharField(max_length=100, default='', null=False, blank=False, verbose_name=_('nombre de la moneda país'))
    currency_symbol = models.CharField(max_length=6, default='', null=False, blank=False, verbose_name=_('simbolo de la moneda país'))
    continente = models.ForeignKey(Continent, null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Continente'), related_name='countries_continent')
    email_contacto = models.CharField(max_length=602, null=True, blank=True, verbose_name=_('Correo de Contacto '))

    def __str__(self):
        return self.pais

    class Meta:
        db_table = 'paises'
        verbose_name = _('Pais')
        verbose_name_plural = _('Paises')
        get_latest_by = 'pais'
        ordering = ('pais',)

class Cities(BaseModel):
    ciudad = models.CharField(max_length=60, null=False, blank=False, verbose_name=_('Ciudad'))
    pais = models.ForeignKey('geography.Countries', on_delete=models.PROTECT, verbose_name=_('País'), related_name='cities_country')

    def __str__(self):
        return self.ciudad

    class Meta:
        db_table = 'ciudades'
        verbose_name = _('Ciudad')
        verbose_name_plural = _('Ciudades')
        get_latest_by = 'ciudad'
        ordering = ('ciudad',)
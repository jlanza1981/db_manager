from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.countries import Paises
from infrastructure.models.sections import Secciones


class Seo(Modelo):
    titulo = models.CharField(
        max_length=250, null=False, blank=False, verbose_name=_('Titulo'))
    codigo_google = models.CharField(
        max_length=20, null=False, blank=False, verbose_name=_('Codigo Google Analitics'))
    verificacion_google = models.CharField(
        max_length=50, null=False, blank=False, default='', verbose_name=_('Codigo de Verificación Google'))
    codigo_google4 = models.CharField(
        max_length=20, null=True, blank=True, verbose_name=_('Codigo Google Analitics 4'))
    verificacion_google4 = models.CharField(
        max_length=50, null=True, blank=True, default='', verbose_name=_('Codigo de Verificación Google Analitics 4'))
    descripcion = models.TextField(
        null=False, blank=False, default='', verbose_name=_('Descripción'))
    keywords = models.TextField(
        null=False, blank=False, default='', verbose_name=_('Keywords'))
    h1 = models.TextField(
        null=True, blank=True, verbose_name=_('Texto H1'))
    h2 = models.TextField(
        null=True, blank=True, verbose_name=_('Texto H2'))
    pais = models.ManyToManyField(
        Paises,
        verbose_name=_('Paises'))
    seccion = models.ManyToManyField(
        Secciones,
        verbose_name=_('Secciones de la Página'))

    def __str__(self):
        return str(self.titulo)

    class Meta:
        db_table = 'seo_textos'
        verbose_name = _('Texto SEO')
        verbose_name_plural = _('Textos SEO')
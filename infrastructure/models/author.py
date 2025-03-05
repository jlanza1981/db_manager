from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.countries import Paises


class Autor(Modelo):

    nombre = models.CharField(
        max_length=200, null=False, blank=False, verbose_name=_('Nombre'))
    apellido = models.CharField(
        max_length=200, null=False, blank=False, verbose_name=_('Apellido'))
    cedula = models.CharField(
        max_length=15,
        null=True,
        blank=True,
        db_index=True,
        unique=True,
        verbose_name=_('Documento de Identidad'))
    telefono = models.CharField(
        max_length=20, null=True, blank=True, verbose_name=_('Teléfono'))
    correo = models.EmailField(
        max_length=80,
        null=False,
        blank=False,
        db_index=True,
        unique=True,
        verbose_name=_('Correo Electronico'))
    activo = models.BooleanField(default=True, verbose_name=_('Activo'))
    pais = models.ForeignKey(
        Paises,
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        verbose_name=_('Pais de Origen'))

    def __str__(self):
        return u'%s' % self.nombre + self.apellido

    class Meta:
        verbose_name = _('Autor')
        verbose_name_plural = _('Autores')
        db_table = 'blog_autor'
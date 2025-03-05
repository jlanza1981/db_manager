from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.afldoAffiliates import Afiliados as UsuariosAfiliados
from infrastructure.models.afldoBaseModel import Modelo

TIPOS_CHOICES = (
    (('P'), _('Página Web')),
    (('A'), _('App'))
)
class PaginasApps(Modelo):

    afiliado = models.ForeignKey(
        UsuariosAfiliados, blank=False, null=False,
        on_delete=models.CASCADE,
        related_name='paginas_apps'
    )
    url = models.CharField(
        max_length=150,
        null=False,
        blank=False
    )
    tipo = models.CharField(
        max_length=2,
        choices=TIPOS_CHOICES,
        blank=False,
        null=False
    )

    def __str__(self):
        return '%s, %s' % (self.afiliado.codigo, self.url)

    class Meta:
        db_table = 'afldo_paginas_y_apps'
        verbose_name = _('Página o App')
        verbose_name_plural = _('Páginas o Apps')
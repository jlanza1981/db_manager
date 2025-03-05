from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.banners import Banners
from infrastructure.models.baseModel import Modelo
from infrastructure.models.countries import Paises
from infrastructure.models.sections import Secciones


class BannersSecciones(Modelo):
    TIPO = (('P', _('Principal')),
            ('S', _('Promocional')))
    banners = models.ForeignKey(Banners, related_name='banners', on_delete=models.CASCADE)
    pais_seccion = models.ForeignKey(Paises, related_name='pais_seccion', verbose_name=_('País'),on_delete=models.PROTECT)
    seccion = models.ForeignKey(
        Secciones,
        related_name='secciones',
        verbose_name=_('Sección de la Pagina'),
        on_delete=models.PROTECT)
    tipo = models.CharField(
        max_length=1,
        null=False,
        blank=True,
        default='P',
        choices=TIPO, verbose_name=_('Tipo de Banner'))
    class Meta:
        db_table = 'banners_pais_seccion'
        verbose_name = _('Banners por Pais y Sección')
        verbose_name_plural = _('Banners por Paises y Secciones')
        unique_together = (('pais_seccion', 'seccion'), )
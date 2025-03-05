from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.afldoAffiliatesMultimedia import MultimediaAffiliate
from infrastructure.models.afldoAffiliatesWebSection import AffiliatesWebSection
from infrastructure.models.afldoBanners import BannersAffiliate
from infrastructure.models.countries import Paises


class BannersSeccionesAffiliate(models.Model):
    banners = models.ForeignKey(BannersAffiliate, related_name='banners', on_delete=models.CASCADE)
    pais = models.ForeignKey(Paises, null=True, related_name='banners_secciones', verbose_name=_('País'), on_delete=models.CASCADE)
    seccion = models.ForeignKey(AffiliatesWebSection, related_name='banners_secciones', on_delete=models.CASCADE,
                                verbose_name=_('Sección de la Pagina'))

    class Meta:
        db_table = 'afldo_banners_pais_seccion'
        verbose_name = _('Afiliado Banners por Pais y Sección')
        verbose_name_plural = _('Afiliado Banners por Paises y Secciones')
        unique_together = (('pais', 'seccion'),)
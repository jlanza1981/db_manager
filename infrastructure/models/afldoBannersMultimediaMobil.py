from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.afldoAffiliatesMultimedia import MultimediaAffiliate
from infrastructure.models.afldoBanners import BannersAffiliate


class BannersMultimediaMovilAffiliate(models.Model):

    banner = models.ForeignKey(BannersAffiliate, related_name='banners_multimedia_movil_affiliate', on_delete=models.CASCADE)
    multimedia = models.ForeignKey(MultimediaAffiliate, related_name='multimedia_movil_affiliate', on_delete=models.CASCADE)
    posicion = models.PositiveIntegerField(
        null=False, blank=False, default=1, verbose_name=_('Posición'))
    titulo = models.CharField(
        max_length=200, null=True, blank=True, verbose_name=_('Titulo'))
    activo = models.BooleanField(null=False, blank=False, default=True, verbose_name=_('Activo'))
    url_enlace = models.URLField(
        max_length=300,
        null=True,
        blank=True,
        default="",
        verbose_name=_('URL Pagina'))
    created_at = models.DateTimeField(
        editable=False, auto_now_add=True, verbose_name=_('Fecha de Creación'))
    updated_at = models.DateTimeField(
        editable=False,
        auto_now=True,
        verbose_name=_('Fecha de Actualización'))

    class Meta:
        db_table = 'afldo_banners_multimedia_movil'
        verbose_name = _('Afiliado Banners Multimedia Movil')
        verbose_name_plural = _('Afiliado Banners Multimedia Movil')
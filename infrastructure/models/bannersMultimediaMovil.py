from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.softDeletionModel import SoftDeletionModel
from infrastructure.models.banners import Banners
from infrastructure.models.multimedia import Multimedia


class BannersMultimediaMovil(SoftDeletionModel):

    banner = models.ForeignKey(Banners, related_name='banner_movil',on_delete=models.CASCADE)
    multimedia = models.ForeignKey(Multimedia, related_name='multimedia_movil',on_delete=models.CASCADE)
    posicion = models.PositiveIntegerField(
        null=False, blank=False, default=1, verbose_name=_('Posición'))
    titulo = models.CharField(
        max_length=500, null=True, blank=True, verbose_name=_('Titulo'))
    url_enlace = models.URLField(
        max_length=500,
        null=True,
        blank=True,
        default="",
        verbose_name=_('URL Pagina'))

    class Meta:
        db_table = 'banners_multimedia_movil'
        verbose_name = _('Banners Multimedia Movil')
        verbose_name_plural = _('Banners Multimedia Movil')
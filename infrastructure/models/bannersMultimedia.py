from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.softDeletionModel import SoftDeletionModel
from infrastructure.models.banners import Banners
from infrastructure.models.multimedia import Multimedia

class BannersMultimedia(SoftDeletionModel):

    banner = models.ForeignKey(Banners, related_name='banner', on_delete=models.CASCADE)
    multimedia = models.ForeignKey(Multimedia, related_name='multimedia',on_delete=models.CASCADE)
    posicion = models.PositiveIntegerField(
        null=False, blank=False, default=1, verbose_name=_('Posición'))
    titulo = models.CharField(
        max_length=500, null=True, blank=True, verbose_name=_('Titulo'))
    subtitulo = models.CharField(
        max_length=500, null=True, blank=True, verbose_name=_('Subtitulo'))
    url_video = models.URLField(
        max_length=300,
        null=True,
        blank=True,
        default="",
        verbose_name=_('URL del video de youtube'))
    url_enlace = models.URLField(
        max_length=500,
        null=True,
        blank=True,
        default="",
        verbose_name=_('URL Pagina'))

    class Meta:
        db_table = 'banners_multimedia'
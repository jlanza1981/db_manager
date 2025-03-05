from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.detailCategory import DetalleCategoria


class DetalleCategoriaVideos(Modelo):
    detalle = models.ForeignKey(DetalleCategoria, on_delete=models.PROTECT)
    url_video = models.URLField(
        max_length=300,
        null=True,
        blank=True,
        default="",
        verbose_name=_('URL del video'))

    class Meta:
        db_table = 'detalle_categorias_videos'
        verbose_name = _('Requisito de Detalle de Categoria')
        verbose_name_plural = _('Requisitos de Detalles de Categorias')
from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.baseModel import Modelo
from infrastructure.models.detailCategory import DetalleCategoria
from infrastructure.models.multimedia import Multimedia


class DetalleCategoriaRequisitos(Modelo):
    def rename_foto(self, filename):
        return path_and_rename("DetalleCategoria", filename)

    detalle = models.ForeignKey(DetalleCategoria, on_delete=models.CASCADE)
    titulo = models.CharField(
        max_length=200, null=False, blank=False, verbose_name=_('Titulo'))
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción'))
    imagen = models.ForeignKey(Multimedia, null=True,on_delete=models.CASCADE)

    class Meta:
        db_table = 'detalle_categorias_requisitos'
        verbose_name = _('Requisito de Detalle de Categoria')
        verbose_name_plural = _('Requisitos de Detalles de Categorias')
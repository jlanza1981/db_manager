from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.softDeletionModel import SoftDeletionModel
from infrastructure.models.multimedia import Multimedia
TIPO = (
    ('I', _('Idiomas')), ('S', _('College')),
    ('U', _('Bachillerato')),
     ('C', _('Campamentos'))
)

class DetalleCategoria(SoftDeletionModel):
    tipo = models.CharField(
        max_length=1,
        null=False,
        blank=True,
        db_index=True,
        unique=True,
        choices=TIPO)
    titulo = models.CharField(
        max_length=200, null=False, blank=False, verbose_name=_('Titulo'))
    subtitulo = models.CharField(
        max_length=200, null=True, blank=True, verbose_name=_('Subtitulo'))
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción'))
    multimedia = models.ManyToManyField(Multimedia)
    portada = models.ForeignKey(Multimedia, related_name='portada_catalogo', blank=True, null=True,on_delete=models.SET_NULL)
    catalogo = models.ForeignKey(Multimedia, related_name='catalogo', blank=True, null=True,on_delete=models.SET_NULL)

    def __str__(self):
        return self.titulo

    class Meta:
        db_table = 'detalle_categorias'
        verbose_name = _('Detalle de Categoria')
        verbose_name_plural = _('Detalles de Categorias')
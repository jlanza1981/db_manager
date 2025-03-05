from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.baseModel import Modelo
from infrastructure.models.multimedia import Multimedia

TIPO = (
    ('P', _('Principal')),
    ('S', _('Promocional'))
)

class Banners(Modelo):

    def rename_archivo(self, filename):
        return path_and_rename("banners", filename)

    multimedia = models.ManyToManyField(Multimedia, through='BannersMultimedia')
    multimedia_movil = models.ManyToManyField(Multimedia, through='BannersMultimediaMovil', related_name='movil')
    tipo = models.CharField(
        max_length=1,
        null=False,
        blank=True,
        default='P',
        choices=TIPO, verbose_name=_('Tipo de Banner'))
    fecha_inicio = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    fecha_final = models.DateField(null=True, blank=True, verbose_name=_('Fecha Final'))

    def __str__(self):
        return self.titulo

    class Meta:
        db_table = 'banners'
        verbose_name = _('Banner')
        verbose_name_plural = _('Banners')
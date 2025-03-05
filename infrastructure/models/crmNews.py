from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.baseModel import Modelo

class Noticias(Modelo):
    def rename_foto(self, filename):
        return path_and_rename("noticias_crm", filename)

    nombre = models.CharField(
        max_length=200, null=False, blank=False, verbose_name=_('Titulo'))
    contenido = models.TextField(verbose_name=_('Detalle'), )
    imagen = models.FileField(
        max_length=200,
        null=True,
        blank=True,
        upload_to=rename_foto,
        verbose_name=_('Imagen'))
    estatus = models.BooleanField(
        default=True, verbose_name=_('Estatus'))
    hora = models.TimeField(
        auto_now_add=True, editable=False, verbose_name=_('Hora de Creación'))

    def __str__(self):
        return u'%s' % self.nombre

    class Meta:
        verbose_name = _('noticia')
        verbose_name_plural = _('noticias')
        db_table = 'noticias'
        ordering = ('-created_at', )
        get_latest_by = 'created_at'
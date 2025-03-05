from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.baseModel import Modelo
from infrastructure.models.countries import Paises
from infrastructure.models.multimedia import Multimedia


class ResponsabilidadSocial(Modelo):
    def rename_archivo(self, filename):
        return path_and_rename("responsabilidad_social", filename)

    pais = models.ManyToManyField(Paises)
    titulo = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Titulo'))
    multimedia = models.ManyToManyField(Multimedia)
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción'))

    def __str__(self):
        return self.titulo

    class Meta:
        db_table = 'responsabilidad_social'
        verbose_name = _('Responsabilidad Social')
        verbose_name_plural = _('Responsabilidades Sociales')
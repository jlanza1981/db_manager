from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.baseModel import Modelo
from infrastructure.models.countries import Paises
from infrastructure.models.multimedia import Multimedia


class Agradecimientos(Modelo):
    def rename_archivo(self, filename):
        return path_and_rename("agradecimientos", filename)

    pais = models.ManyToManyField(Paises)
    titulo = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Titulo'))
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción'))
    multimedia = models.ManyToManyField(Multimedia)

    def __str__(self):
        return self.titulo

    class Meta:
        db_table = 'agradecimientos'
        verbose_name = _('Agradecimiento')
        verbose_name_plural = _('Agradecimientos')
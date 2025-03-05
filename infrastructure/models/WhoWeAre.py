from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.baseModel import Modelo
from infrastructure.models.multimedia import Multimedia


class QuienesSomos(Modelo):
    def rename_archivo(self, filename):
        return path_and_rename("quienes_somos", filename)

    titulo = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Titulo'))
    vision = models.TextField(
        null=False, blank=False, verbose_name=_('Visión'))
    mision = models.TextField(
        null=False, blank=False, verbose_name=_('Misión'))
    resena = models.TextField(
        null=False, blank=False, verbose_name=_('Reseña'))
    quienes_somos = models.TextField(null=False, blank=True, default='', verbose_name=_('Quienes Somos'))
    multimedia = models.ManyToManyField(Multimedia)

    def __str__(self):
        return self.titulo

    class Meta:
        db_table = 'quienes_somos'
        verbose_name = _('Quienes Somos')
        verbose_name_plural = _('Quienes Somos')
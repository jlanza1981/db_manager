from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.softDeletionModel import SoftDeletionModel
from infrastructure.models.typeHostingServices import TipoServicio

"""Servicios que ofrece los alojamientos """
class ServiciosAlojamiento(SoftDeletionModel):

    def rename_archivo(self, filename):
        return path_and_rename("servicios", filename)

    tipo_servicio = models.ManyToManyField(TipoServicio, verbose_name=_('Tipo de Servicio'))
    archivo = models.FileField(null=True, blank=True,  upload_to=rename_archivo, verbose_name=_('Archivo'))
    descripcion = models.TextField(null=False, blank=False, verbose_name=_('Descripción'), default='')

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'servicios'
        verbose_name = _('Servicio')
        verbose_name_plural = _('Servicios')
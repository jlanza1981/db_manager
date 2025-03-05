from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.softDeletionModel import SoftDeletionModel
from infrastructure.models.countries import Paises
from infrastructure.models.sections import Secciones


class Testimonios(SoftDeletionModel):

    def rename_archivo(self, filename):
        return path_and_rename("testimonios", filename)

    pais = models.ForeignKey(
        Paises,
        null=False,
        blank=False,
        default='CAN',
        on_delete=models.CASCADE,
        verbose_name=_('Pais de Residencia'))

    secciones = models.ForeignKey(
        Secciones,
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        verbose_name=_('Secciones de la Pagina'))
    nombre = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Nombre'))
    apellido = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Apellido'))
    email = models.EmailField(
        max_length=80,
        null=True,
        blank=True,
        verbose_name=_('Correo Electronico'))
    testimonial = models.TextField(
        null=True, blank=True, verbose_name=_('Testimonio'))

    archivo = models.FileField(
        null=True,
        blank=True,
        upload_to=rename_archivo,
        verbose_name=_('Archivo'))
    url_video = models.URLField(
        max_length=300,
        null=True,
        blank=True,
        default="",
        verbose_name=_('URL del video de youtube'))


    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'testimonios'
        verbose_name = _('Testimonio')
        verbose_name_plural = _('Testimonios')
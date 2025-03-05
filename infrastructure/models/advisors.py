from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.baseModel import Modelo
from infrastructure.models.countries import Paises

GENERO_CHOICES = (
    ('m', _('Masculino')),
    ('f', _('Femenino')),
)

class Asesores(Modelo):

    def rename_foto(self, filename):
        return path_and_rename("asesores", filename)

    nombre = models.CharField(
        max_length=200, null=False, blank=False, verbose_name=_('Nombre'))
    apellido = models.CharField(
        max_length=200, null=False, blank=False, verbose_name=_('Apellido'))
    cedula = models.CharField(
        max_length=15,
        null=False,
        blank=False,
        db_index=True,
        unique=True,
        verbose_name=_('Documento de Identidad'))
    edad = models.PositiveIntegerField(
        null=False, blank=False, default=0, verbose_name=_('Edad'))
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción'))
    genero = models.CharField(
        choices=GENERO_CHOICES,
        max_length=15,
        null=False,
        blank=False,
        verbose_name=_('Genero'))
    telefono = models.CharField(
        max_length=20, null=False, blank=False, verbose_name=_('Teléfono'))
    correo = models.EmailField(
        max_length=80,
        null=False,
        blank=False,
        db_index=True,
        unique=True,
        verbose_name=_('Correo Electronico'))
    foto = models.FileField(
        max_length=200,
        null=False,
        blank=False,
        upload_to=rename_foto,
        verbose_name=_('Foto'))
    fecha_nacimiento = models.DateField(
        auto_now_add=False,
        editable=True,
        null=False,
        blank=False,
        verbose_name=_('Fecha de Nacimiento'))
    activo = models.BooleanField(default=True, verbose_name=_('Activo'))
    pais = models.ForeignKey(
        Paises,
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        verbose_name=_('Pais de Asesoria'))

    def __str__(self):
        return self.nombre + " " + self.apellido

    class Meta:
        db_table = 'asesores'
        verbose_name = _('Asesor')
        verbose_name_plural = _('Asesores')
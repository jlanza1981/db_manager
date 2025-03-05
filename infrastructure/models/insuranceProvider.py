from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.baseModel import Modelo
from infrastructure.models.countries import Paises
from infrastructure.models.multimedia import Multimedia
from infrastructure.models.servicesLC import ServiciosLC


class ProveedorSeguros(Modelo):
    def rename_foto(self, filename):
        return path_and_rename("proveedor_seguros", filename)

    nombre = models.CharField(
        max_length=200,
        null=False,
        blank=False,
        verbose_name=_('Nombre Empresa'))
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción'))
    logo = models.FileField(
        max_length=200,
        null=False,
        blank=False,
        upload_to=rename_foto,
        verbose_name=_('Logo'))
    url = models.SlugField(max_length=250, null=False, blank=False)
    multimedia = models.ManyToManyField(Multimedia)
    pais = models.ManyToManyField(Paises, through="ProveedorPaises")
    activo = models.BooleanField(default=True, verbose_name=_('Activo'))
    servicio = models.ForeignKey(ServiciosLC, null=False, blank=False, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre

    def save(self, *args, **kwargs):
        self.url = slugify(self.nombre)
        super(ProveedorSeguros, self).save(*args, **kwargs)

    class Meta:
        db_table = 'proveedor_seguros'
        verbose_name = _('Proveedor de seguro')
        verbose_name_plural = _('Proveedores de seguros')
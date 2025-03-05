from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename

class MultimediaAffiliate(models.Model):
    def rename_archivo(self, filename):
        return path_and_rename("multimedia", filename)
    archivo = models.CharField(
        null=False,
        blank=False,
        max_length=50,
        verbose_name=_('Archivo'))
    nombre_archivo = models.CharField(null=False, blank=False, max_length=150)
    sm = models.CharField(null=False, blank=False, max_length=50)
    md = models.CharField(null=False, blank=False, max_length=50)
    lg = models.CharField(null=False, blank=False, max_length=50)
    tipo_archivo = models.CharField(null=False, blank=False, max_length=1)
    titulo = models.CharField(null=False, blank=False, max_length=150)
    texto_alternativo = models.CharField(
        null=False, blank=False, max_length=150)
    path = models.CharField(
        null=False,
        blank=False,
        max_length=100,
        verbose_name=_('Nombre directorio'))

    created_at = models.DateTimeField(
        auto_now_add=True, editable=False, verbose_name=_('Fecha de Creación'))
    updated_at = models.DateTimeField(
        auto_now=True,
        editable=False,
        verbose_name=_('Fecha de Actualización'))

    def __str__(self):
        return self.nombre_archivo

    class Meta:
        db_table = 'afldo_multimedia'
        verbose_name = _('Afiliado Multimedia')
        verbose_name_plural = _('Afiliado Multimedias')
        permissions = [
            ("add_afldo_multimedia", "Can add afiliado Multimedias"),
            ("change_afldo_multimedia", "Can change afiliado Multimedias"),
            ("delete_afldo_multimedia", "Can delete afiliado Multimedias"),
            ("view_afldo_multimedia", "Can view afiliado Multimedias"),
        ]
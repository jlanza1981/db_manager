from django.db import models
from django.utils.translation import gettext_lazy as _

class AffiliatesWebSection(models.Model):

    # Inicio
    # Generar Enlace
    # Herramientas
    nombre = models.CharField(
        max_length=100,
        null=False,
        blank=False,
        verbose_name=_('Nombre de Sección'))

    created_at = models.DateTimeField(
        auto_now_add=True, editable=False, verbose_name=_('Fecha de Creación'))
    updated_at = models.DateTimeField(
        auto_now=True,
        editable=False,
        verbose_name=_('Fecha de Actualización'))

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'afldo_secciones'
        verbose_name = _('Afiliado Sección')
        verbose_name_plural = _('Afiliado Secciones')
        permissions = [
            ("add_afldo_secciones", "Can add afiliado Secciones"),
            ("change_afldo_secciones", "Can change afiliado Secciones"),
            ("delete_afldo_secciones", "Can delete afiliado Secciones"),
            ("view_afldo_secciones", "Can view afiliado Secciones"),
        ]
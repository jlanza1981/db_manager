from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo

class TemplateCorreo(Modelo):
    nombre = models.CharField(max_length=200, default='nombre template')
    asunto = models.CharField(max_length=255, default='asunto template')
    contenido = models.TextField(blank=True)
    json = models.TextField(blank=True)

    class Meta:
        db_table = 'template_correo'
        verbose_name = _('Template de Correo')
        verbose_name_plural = _('Templates de Correos')
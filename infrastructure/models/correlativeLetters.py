from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo

class LetrasCorrelativos(Modelo):
    letra = models.CharField(
        max_length=1,default='', verbose_name=_('Letra del Correlativo'))
    tabla = models.CharField(
        max_length=30, null=True, blank=True, verbose_name=_('Tabla del Correlativo'))
    class Meta:
        db_table = 'letras_correlativos'
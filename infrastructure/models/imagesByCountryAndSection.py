from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.imagesByCountry import PaisesImagenes
from infrastructure.models.sections import Secciones


class PaisesImagenesSeccion(models.Model):
    pais_imagen = models.ForeignKey(PaisesImagenes, on_delete=models.CASCADE)
    seccion = models.ForeignKey(Secciones,on_delete=models.CASCADE)

    class Meta:
        db_table = 'paises_imagen_seccion'
        verbose_name = _('Imagen de Paises por Seccion')
        verbose_name_plural = _('Imagenes de Paises por Secciones')
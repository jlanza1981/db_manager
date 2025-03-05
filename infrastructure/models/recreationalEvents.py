from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify

from infrastructure.models.baseModel import Modelo
from infrastructure.models.citys import Ciudades
from infrastructure.models.countries import Paises
from infrastructure.models.multimedia import Multimedia
from infrastructure.models.recreationalEventCategories import CategoriasEvento
from infrastructure.models.recreationalEventDates import FechasEvento


class Evento(Modelo):
    nombre = models.TextField(
        null=False,
        blank=False,
        default='Evento',
        verbose_name=_('Nombre del Evento'))
    url = models.SlugField(max_length=255, null=False, blank=False)
    pais = models.ForeignKey(Paises, verbose_name=_('País'),on_delete=models.PROTECT)
    ciudad = models.ForeignKey(Ciudades, verbose_name=_('Ciudad'),on_delete=models.PROTECT)
    lugar = models.TextField(
        null=False,
        blank=False,
        verbose_name=_('lugar donde se realiza el evento'))
    ubicacion = models.TextField(
        null=False,
        blank=False,
        verbose_name=_('mapa de la ubicacion del evento'))
    descripcion_evento = models.TextField(
        null=False, blank=False, verbose_name=_('descripcion del evento'))
    fechas = models.ManyToManyField(FechasEvento)
    multimedia = models.ManyToManyField(Multimedia)
    categorias = models.ForeignKey(
        CategoriasEvento, verbose_name=_('Categoría'),on_delete=models.CASCADE)


    def __str__(self):
        return self.nombre

    def save(self, *args, **kwargs):
        self.url = '{0}-{1}'.format(slugify(self.nombre[:250]), self.pk)
        super(Evento, self).save(*args, **kwargs)

    class Meta:
        db_table = 'eventos_lc'
        verbose_name = _('evento en ciudad donde lc opera')
        verbose_name_plural = _('eventos en ciudades donde lc opera')
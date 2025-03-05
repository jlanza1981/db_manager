from django.db import models
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _

from infrastructure.models.softDeletionModel import SoftDeletionModel
from infrastructure.models.citys import Ciudades
from infrastructure.models.imagesByCountry import PaisesImagenes
from infrastructure.models.institution import Institucion
from infrastructure.models.multimedia import Multimedia
from infrastructure.models.recreationalEventDates import FechasEvento


class EventoExpomundo(SoftDeletionModel):
    nombre = models.TextField(
        null=False,
        blank=False,
        default='Evento',
        verbose_name=_('Nombre del Evento'))
    pais = models.ForeignKey(PaisesImagenes, verbose_name=_('País'), on_delete=models.PROTECT)
    ciudad = models.ForeignKey(
        Ciudades, verbose_name=_('Ciudad'), on_delete=models.PROTECT)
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
    horario = models.ManyToManyField(
        FechasEvento, verbose_name=_('descripcion del evento'))
    multimedia = models.ManyToManyField(Multimedia)
    instituciones = models.ManyToManyField(
        Institucion, verbose_name='institución que participará en el evento')
    cantidad_cupos = models.IntegerField(verbose_name=_('Cantidad de cupos'))
    cupos_disponibles = models.IntegerField(
        verbose_name=_('Cupos disponibles'))
    slug = models.SlugField(max_length=255)


    def __str__(self):
        return self.nombre

    def save(self, *args, **kwargs):
        self.slug = '{0}-{1}'.format(slugify(self.nombre[:250]), self.pk)
        super(EventoExpomundo, self).save(*args, **kwargs)

    class Meta:
        db_table = 'evento_expomundo'
        verbose_name = _('evento expomundo')
        verbose_name_plural = _('eventos expomundo')
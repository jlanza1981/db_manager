from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify

from core.models import SoftDeletionModel, BaseModel  # Para WorldExpoEvent

class EventHour(BaseModel):
    hora_inicio = models.TimeField(blank=False, verbose_name=_('hora de inicio del evento'))
    hora_fin = models.TimeField(blank=False, verbose_name=_('hora de fin del evento'))

    class Meta:
        db_table = 'horas_evento'
        verbose_name = _('hora del evento')
        verbose_name_plural = _('horas del evento')

class EventDate(BaseModel):
    fecha = models.DateField(blank=False, verbose_name=_('Fecha del evento'))
    fecha_fin = models.DateField(blank=True, null=True, verbose_name=_('Fecha final del evento'))
    horas = models.ManyToManyField(EventHour, verbose_name=_('Horas del evento'))

    class Meta:
        db_table = 'fechas_evento'
        verbose_name = _('fecha del evento')
        verbose_name_plural = _('fechas del evento')

class EventCategory(BaseModel):
    descripcion = models.TextField(verbose_name=_('descripcion de la categoría'))

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'categorias_evento'
        verbose_name = _('categoria de evento')
        verbose_name_plural = _('categorias de evento')

class CompanyEvent(BaseModel):
    nombre = models.TextField(null=False, blank=False, default='Evento', verbose_name=_('Nombre del Evento'))
    url = models.SlugField(max_length=255, null=False, blank=False)
    pais = models.ForeignKey('geography.Countries', verbose_name=_('País'), on_delete=models.PROTECT, related_name='company_event_country')
    ciudad = models.ForeignKey('geography.Cities', verbose_name=_('Ciudad'), on_delete=models.PROTECT, related_name='company_event_city')
    lugar = models.TextField(null=False, blank=False, verbose_name=_('lugar donde se realiza el evento'))
    ubicacion = models.TextField(null=False, blank=False, verbose_name=_('mapa de la ubicacion del evento'))
    descripcion_evento = models.TextField(null=False, blank=False, verbose_name=_('descripcion del evento'))
    fechas = models.ManyToManyField(EventDate)
    multimedia = models.ManyToManyField('media.Multimedia')
    categorias = models.ForeignKey('events.EventCategory', verbose_name=_('Categoría'), on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = '{0}-{1}'.format(slugify(self.nombre[:250]), self.pk or '')
        super().save(*args, **kwargs)

    class Meta:
        db_table = 'eventos_lc'
        verbose_name = _('evento en ciudad donde lc opera')
        verbose_name_plural = _('eventos en ciudades donde lc opera')

class EventRating(BaseModel):
    usuario = models.ManyToManyField('core.User')
    user_rating = models.DecimalField(max_digits=2, decimal_places=1)
    rating = models.DecimalField(max_digits=2, decimal_places=1)
    evento = models.ForeignKey('events.CompanyEvent', on_delete=models.CASCADE, verbose_name=_('Evento'), related_name='event_rating_event')

    class Meta:
        db_table = 'rating_evento'
        verbose_name = _('Calificación del Evento')
        verbose_name_plural = _('Calificaciones de los Eventos')
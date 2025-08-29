from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify

from core.models import SoftDeletionModel, BaseModel

class WorldExpoEvent(SoftDeletionModel):
    nombre = models.TextField(null=False, blank=False, default='Evento', verbose_name=_('Nombre del Evento'))
    pais = models.ForeignKey('core.CountriesImages', verbose_name=_('País'), on_delete=models.PROTECT)
    ciudad = models.ForeignKey('geography.Cities', verbose_name=_('Ciudad'), on_delete=models.PROTECT)
    lugar = models.TextField(null=False, blank=False, verbose_name=_('lugar donde se realiza el evento'))
    ubicacion = models.TextField(null=False, blank=False, verbose_name=_('mapa de la ubicacion del evento'))
    descripcion_evento = models.TextField(null=False, blank=False, verbose_name=_('descripcion del evento'))
    horario = models.ManyToManyField('events.EventDate', verbose_name=_('descripcion del evento'))
    multimedia = models.ManyToManyField('media.Multimedia')
    instituciones = models.ManyToManyField('institutions.Institution', verbose_name='institución que participará en el evento')
    cantidad_cupos = models.IntegerField(verbose_name=_('Cantidad de cupos'))
    cupos_disponibles = models.IntegerField(verbose_name=_('Cupos disponibles'))
    slug = models.SlugField(max_length=255)

    def __str__(self):
        return self.nombre

    def save(self, *args, **kwargs):
        if not self.slug:
            provisional = slugify(self.nombre[:250])
            super().save(*args, **kwargs)
            if not self.slug:
                self.slug = f'{provisional}-{self.pk}'
                super().save(update_fields=['slug'])
        else:
            super().save(*args, **kwargs)

    class Meta:
        db_table = 'evento_expomundo'
        verbose_name = _('evento expomundo')
        verbose_name_plural = _('eventos expomundo')

class EventReservation(BaseModel):
    nombres = models.CharField(max_length=100, null=False, blank=False, verbose_name=_('Nombre'))
    apellido = models.CharField(max_length=100, null=False, blank=False, verbose_name=_('Apellido'))
    ci = models.CharField(max_length=20, null=False, blank=False, verbose_name=_('Número de identificación'))
    correo_electronico = models.EmailField(null=False, blank=False, verbose_name=_('Correo Electrónico'))
    pais = models.ForeignKey('geography.Countries', null=False, blank=False, verbose_name=_('País donde vive'), on_delete=models.PROTECT)
    ciudad = models.ForeignKey('geography.Cities', on_delete=models.PROTECT, null=False, blank=False, verbose_name=_('Ciudad donde vive'))
    fecha_reserva = models.DateField(auto_now_add=True)
    fecha_evento = models.IntegerField(default=0, verbose_name=_('id_fecha del evento'))
    hora_evento = models.IntegerField(default=0, verbose_name=_('id_hora del evento'))
    evento = models.ForeignKey(WorldExpoEvent, on_delete=models.CASCADE, verbose_name=_('Evento al que desea asistir'))
    telefono = models.CharField(max_length=20, null=True, blank=True, verbose_name=_('Telefono'))
    nacionalidad = models.CharField(max_length=50, null=True, blank=True, verbose_name=_('Nacionalidad'))

    def save(self, *args, **kwargs):
        if self.evento_id:
            WorldExpoEvent.objects.filter(pk=self.evento_id).update(cupos_disponibles=models.F('cupos_disponibles') - 1)
        super(EventReservation, self).save(*args, **kwargs)

    class Meta:
        db_table = 'reserva_evento'
        verbose_name = _('Reserva evento expomundo')
        verbose_name_plural = _('Reservas eventos expomundo')

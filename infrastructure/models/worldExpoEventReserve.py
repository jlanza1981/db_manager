from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.citys import Ciudades
from infrastructure.models.countries import Paises
from infrastructure.models.worldExpoEvent import EventoExpomundo


class ReservaEvento(Modelo):
    nombres = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Nombre'))
    apellido = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Apellido'))
    ci = models.CharField(
        max_length=20,
        null=False,
        blank=False,
        verbose_name=_('Número de identificación'))
    correo_electronico = models.EmailField(
        null=False, blank=False, verbose_name=_('Correo Electrónico'))
    pais = models.ForeignKey(
        Paises,
        null=False,
        blank=False,
        verbose_name=_('País donde vive'),
        on_delete=models.PROTECT)
    ciudad = models.ForeignKey(
        Ciudades,
        on_delete=models.PROTECT,
        null=False,
        blank=False,
        verbose_name=_('Ciudad donde vive'))
    fecha_reserva = models.DateField(default=timezone.now)
    fecha_evento = models.IntegerField(
        default=0, verbose_name=_('id_fecha del evento'))
    hora_evento = models.IntegerField(
        default=0, verbose_name=_('id_hora del evento'))
    evento = models.ForeignKey(
        EventoExpomundo,
        on_delete=models.CASCADE,
        verbose_name=_('Evento al que desea asistir'))
    telefono = models.CharField(
        max_length=20, null=True, blank=True, verbose_name=_('Telefono'))
    nacionalidad = models.CharField(
        max_length=50, null=True, blank=True, verbose_name=_('Nacionalidad'))

    def save(self, *args, **kwargs):
        cupos_disponibles = EventoExpomundo.objects.values(
            'cupos_disponibles').get(
                pk=self.evento.id).get('cupos_disponibles')
        EventoExpomundo.objects.filter(pk=self.evento.id).update(
            cupos_disponibles=int(cupos_disponibles) - 1)
        super(ReservaEvento, self).save(*args, **kwargs)

    class Meta:
        db_table = 'reserva_evento'
        verbose_name = _('Reserva evento expomundo')
        verbose_name_plural = _('Reservas eventos expomundo')
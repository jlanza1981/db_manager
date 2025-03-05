from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify
from infrastructure.models.baseModel import Modelo
from infrastructure.models.multimedia import Multimedia

GRUPO_CHOICES = (
    ('ASESORIA', _('ASESORIA')),
    ('SEGURO MÉDICO',_('SEGURO MÉDICO')),
    ('ALOJAMIENTO', _('ALOJAMIENTO')),
    ('PROCESOS DE VISA',_('PROCESOS DE VISA')),
    ('INTEGRACIÓN', _('INTEGRACIÓN')),
    ('GENERAL', _('GENERAL')),
    ('INMIGRACION', _('INMIGRACION')),
    ('GIMNASIO', _('GIMNASIO')),
    ('CARTA DE CUSTODIA', _('CARTA DE CUSTODIA')),
    ('MENSAJERIA', _('MENSAJERIA'))
)


class ServiciosLC(Modelo):
    nombre = models.CharField(max_length=200, verbose_name=_('Nombre del Servicio'))
    url = models.SlugField(max_length=250, null=False, blank=False)
    icono = models.ForeignKey(Multimedia, related_name='icono', verbose_name=_('Icono'), on_delete=models.CASCADE)
    imagen_inicial = models.ForeignKey(
        Multimedia,
        null=True,
        blank=True,
        related_name='imagen_inicial',
        verbose_name=_('imagen'),
        on_delete=models.CASCADE)
    grupo = models.CharField(
        max_length=30,
        choices=GRUPO_CHOICES,
        default='',
        null=True,
        blank=True,
        verbose_name=_('Grupo'))

    def save(self, *args, **kwargs):
        self.url = slugify(self.nombre)
        super(ServiciosLC, self).save(*args, **kwargs)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'servicios_lc'
        verbose_name = _('Servicio_lc')
        verbose_name_plural = _('Servicios_lc')
from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.citys import Ciudades
from infrastructure.models.countries import Paises
from infrastructure.models.multimedia import Multimedia


class EventosMarketing(Modelo):
    MODALIDAD = (('Presencial', _('Presencial')),
                 ('Webinar', _('Webinar')),
                 ('On-Demand', _('On-Demand')))
    TIPO = (('general', _('General')),
            ('blackfriday', _('Black Friday')),
            ('expo', _('Expo Mundo'))
            )

    nombre = models.CharField(max_length=200, null=False, blank=False, default='', verbose_name=_('Nombre del Evento'))
    tipo = models.CharField(max_length=200, default='', blank=True, null=True, verbose_name=_('codigo del Evento'))
    tipo_evento = models.CharField(max_length=100, default='general', blank=True, null=True, choices=TIPO, verbose_name=_('Tipo de Evento'))
    modalidad = models.CharField(max_length=50, default='', blank=True, null=True, choices=MODALIDAD, verbose_name=_('Modalidad del Evento'))
    fecha_inicio = models.DateField(blank=True, null=True, verbose_name=_('Fecha Inicio Promoción'))
    fecha_fin = models.DateField(blank=True, null=True, verbose_name=_('Fecha Final Promoción'))
    fecha_evento = models.DateField(blank=True, null=True, verbose_name=_('Fecha del Evento'))
    hora_evento= models.TimeField(blank=True, null=True, verbose_name=_('hora del Evento'))
    mas_visto = models.BooleanField(null=False, default=False, blank=False, verbose_name=_('Más Vistos'))
    descripcion = models.TextField(max_length=500,verbose_name=_('Breve Descripción'))
    lugar_evento = models.TextField(max_length=250, blank=True, null=True, verbose_name=_('Lugar del Evento'))
    imagen = models.ForeignKey(Multimedia, blank=True, null=True, on_delete=models.PROTECT)
    url_enlace = models.URLField(
        max_length=300,
        null=True,
        blank=True,
        default="",
        verbose_name=_('URL del video de youtube'))
    ruta = models.URLField(
        max_length=500,
        null=True,
        blank=True,
        default="",
        verbose_name=_('URL Pagina'))
    expositores = models.ManyToManyField('Institucion', related_name='eventos_marketing', through='ExpositoresEventosMarketing')
    pais = models.ForeignKey(Paises, blank=True, null=True, verbose_name=_('País del Evento'), on_delete=models.PROTECT)
    ciudad = models.ForeignKey(Ciudades, blank=True, null=True, verbose_name=_('Ciudad del Evento'), on_delete=models.PROTECT)

    duracion = models.IntegerField(null=True, blank=True, default=60, verbose_name=_('Duración'))
    zoom_webinar_id = models.CharField(max_length=20, null=True, blank=True)
    zoom_webinar_url = models.TextField(null=True, blank=True)
    zoom_webinar_password = models.CharField(max_length=10, null=True, blank=True)


    class Meta:
        db_table = 'eventos_marketing'
        verbose_name = _('Evento Marketing')
        verbose_name_plural = _('Eventos Marketing')
        unique_together = ('fecha_evento', 'hora_evento', 'modalidad')
from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.baseModel import Modelo
from infrastructure.models.marketingEvents import EventosMarketing


class ExpositoresEventosMarketing(Modelo):
    def rename_imagen(self, filename):
        return path_and_rename("Expositores_eventos", filename)


    eventos_marketing = models.ForeignKey(EventosMarketing, on_delete=models.CASCADE)
    institucion = models.ForeignKey('Institucion', on_delete=models.CASCADE, related_name="expositores_eventos_marketing")
    nombre_webinar = models.CharField(max_length=250, null=False, blank=False, default='', verbose_name=_('Nombre del Webinar'))
    descripcion = models.TextField(max_length=500, null=True, blank=True, default='', verbose_name=_('Breve Descripción'))
    nombre_expositor = models.CharField(max_length=250, null=True, blank=True, default='', verbose_name=_('Nombre del Expositor'))
    fecha = models.DateField(null=False, blank=False, verbose_name=_('Fecha del Webinar'))
    hora = models.TimeField(blank=False, null=False, verbose_name=_('hora del Webinar'))
    mas_visto = models.BooleanField(null=False, default=False, blank=False, verbose_name=_('Más Vistos'))
    imagen = models.FileField(
        max_length=200,
        null=True,
        blank=True,
        upload_to=rename_imagen,
        verbose_name=_('Imagen'))
    url_enlace = models.URLField(
        max_length=300,
        null=True,
        blank=True,
        default="",
        verbose_name=_('URL del video de youtube'))
    duracion = models.IntegerField(null=False, blank=False, default=60, verbose_name=_('Duración'))
    zoom_webinar_id = models.CharField(max_length=20, null=True, blank=True)
    zoom_webinar_url = models.TextField(null=True, blank=True)
    zoom_webinar_password = models.CharField(max_length=10, null=True, blank=True)
    evento_facebook = models.CharField(max_length=50, null=True, blank=True, default='', verbose_name=_('Evento Facebook'))

    class Meta:
        db_table = 'expositores_eventos'
        get_latest_by = 'id'
        unique_together = ('institucion', 'fecha', 'hora')
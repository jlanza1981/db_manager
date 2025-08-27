from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify

from infrastructure.models.baseModel import Modelo  # Base legacy
from core.models import SoftDeletionModel  # Para WorldExpoEvent

# NOTA: Modelos migrados desde infrastructure.models.* (recreational*, worldExpo*, ratingEvent)
# Se marcan managed=False para no generar migraciones nuevas sobre tablas existentes.
# Se renombra únicamente el nombre de las clases a inglés. Campos permanecen en español.
# Se crean proxies con los nombres antiguos para compatibilidad (legacy).

# Horario de eventos recreativos
class EventHour(Modelo):
    hora_inicio = models.TimeField(blank=False, verbose_name=_('hora de inicio del evento'))
    hora_fin = models.TimeField(blank=False, verbose_name=_('hora de fin del evento'))
    class Meta:
        db_table = 'horas_evento'
        verbose_name = _('hora del evento')
        verbose_name_plural = _('horas del evento')
        managed = False

# Fechas de eventos (usa EventHour)
class EventDate(Modelo):
    fecha = models.DateField(blank=False, verbose_name=_('Fecha del evento'))
    fecha_fin = models.DateField(blank=True, null=True, verbose_name=_('Fecha final del evento'))
    horas = models.ManyToManyField(EventHour, verbose_name=_('Horas del evento'))
    class Meta:
        db_table = 'fechas_evento'
        verbose_name = _('fecha del evento')
        verbose_name_plural = _('fechas del evento')
        managed = False

# Categorías de eventos recreativos
class EventCategory(Modelo):
    descripcion = models.TextField(verbose_name=_('descripcion de la categoría'))
    def __str__(self):
        return self.descripcion
    class Meta:
        db_table = 'categorias_evento'
        verbose_name = _('categoria de evento')
        verbose_name_plural = _('categorias de evento')
        managed = False

# Evento recreativo en ciudades
class CityEvent(Modelo):
    from infrastructure.models.countries import Paises  # wrapper
    from infrastructure.models.citys import Ciudades  # wrapper
    from media.models import Multimedia  # real
    nombre = models.TextField(null=False, blank=False, default='Evento', verbose_name=_('Nombre del Evento'))
    url = models.SlugField(max_length=255, null=False, blank=False)
    pais = models.ForeignKey(Paises, verbose_name=_('País'), on_delete=models.PROTECT)
    ciudad = models.ForeignKey(Ciudades, verbose_name=_('Ciudad'), on_delete=models.PROTECT)
    lugar = models.TextField(null=False, blank=False, verbose_name=_('lugar donde se realiza el evento'))
    ubicacion = models.TextField(null=False, blank=False, verbose_name=_('mapa de la ubicacion del evento'))
    descripcion_evento = models.TextField(null=False, blank=False, verbose_name=_('descripcion del evento'))
    fechas = models.ManyToManyField(EventDate)
    multimedia = models.ManyToManyField(Multimedia)
    categorias = models.ForeignKey(EventCategory, verbose_name=_('Categoría'), on_delete=models.CASCADE)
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
        managed = False

# Rating de eventos recreativos
class EventRating(Modelo):
    from infrastructure.models.users import Usuarios  # wrapper
    usuario = models.ManyToManyField(Usuarios)
    user_rating = models.DecimalField(max_digits=2, decimal_places=1)
    rating = models.DecimalField(max_digits=2, decimal_places=1)
    evento = models.ForeignKey(CityEvent, on_delete=models.CASCADE)
    class Meta:
        db_table = 'rating_evento'
        verbose_name = _('Calificación del Evento')
        verbose_name_plural = _('Calificaciones de los Eventos')
        managed = False

# Evento Expomundo (usa SoftDeletionModel)
class WorldExpoEvent(SoftDeletionModel):
    from infrastructure.models.imagesByCountry import PaisesImagenes  # wrapper
    from infrastructure.models.citys import Ciudades  # wrapper
    from infrastructure.models.institution import Institucion  # wrapper
    from media.models import Multimedia
    nombre = models.TextField(null=False, blank=False, default='Evento', verbose_name=_('Nombre del Evento'))
    pais = models.ForeignKey(PaisesImagenes, verbose_name=_('País'), on_delete=models.PROTECT)
    ciudad = models.ForeignKey(Ciudades, verbose_name=_('Ciudad'), on_delete=models.PROTECT)
    lugar = models.TextField(null=False, blank=False, verbose_name=_('lugar donde se realiza el evento'))
    ubicacion = models.TextField(null=False, blank=False, verbose_name=_('mapa de la ubicacion del evento'))
    descripcion_evento = models.TextField(null=False, blank=False, verbose_name=_('descripcion del evento'))
    horario = models.ManyToManyField(EventDate, verbose_name=_('descripcion del evento'))
    multimedia = models.ManyToManyField(Multimedia)
    instituciones = models.ManyToManyField(Institucion, verbose_name='institución que participará en el evento')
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
        managed = False

# Reserva a Evento Expomundo
class EventReservation(Modelo):
    from infrastructure.models.countries import Paises
    from infrastructure.models.citys import Ciudades
    nombres = models.CharField(max_length=100, null=False, blank=False, verbose_name=_('Nombre'))
    apellido = models.CharField(max_length=100, null=False, blank=False, verbose_name=_('Apellido'))
    ci = models.CharField(max_length=20, null=False, blank=False, verbose_name=_('Número de identificación'))
    correo_electronico = models.EmailField(null=False, blank=False, verbose_name=_('Correo Electrónico'))
    pais = models.ForeignKey(Paises, null=False, blank=False, verbose_name=_('País donde vive'), on_delete=models.PROTECT)
    ciudad = models.ForeignKey(Ciudades, on_delete=models.PROTECT, null=False, blank=False, verbose_name=_('Ciudad donde vive'))
    fecha_reserva = models.DateField(auto_now_add=True)
    fecha_evento = models.IntegerField(default=0, verbose_name=_('id_fecha del evento'))
    hora_evento = models.IntegerField(default=0, verbose_name=_('id_hora del evento'))
    evento = models.ForeignKey(WorldExpoEvent, on_delete=models.CASCADE, verbose_name=_('Evento al que desea asistir'))
    telefono = models.CharField(max_length=20, null=True, blank=True, verbose_name=_('Telefono'))
    nacionalidad = models.CharField(max_length=50, null=True, blank=True, verbose_name=_('Nacionalidad'))
    def save(self, *args, **kwargs):
        if self.evento_id:
            WorldExpoEvent.objects.filter(pk=self.evento_id).update(cupos_disponibles=models.F('cupos_disponibles') - 1)
        super().save(*args, **kwargs)
    class Meta:
        db_table = 'reserva_evento'
        verbose_name = _('Reserva evento expomundo')
        verbose_name_plural = _('Reservas eventos expomundo')
        managed = False

# Favoritos de evento expomundo
class WorldExpoFavoriteEvent(Modelo):
    from infrastructure.models.users import Usuarios
    usuario = models.ForeignKey(Usuarios, on_delete=models.PROTECT)
    evento = models.ForeignKey(WorldExpoEvent, on_delete=models.CASCADE)
    class Meta:
        db_table = 'favorito_evento_expomundo'
        verbose_name = _('Favorito evento expomundo')
        verbose_name_plural = _('Favoritos eventos expomundo')
        managed = False

# === Proxies legacy (nombres antiguos en español) ===
class HorasEvento(EventHour):
    class Meta:
        proxy = True
        verbose_name = _('hora del evento (legacy)')
        verbose_name_plural = _('horas del evento (legacy)')
class FechasEvento(EventDate):
    class Meta:
        proxy = True
        verbose_name = _('fecha del evento (legacy)')
        verbose_name_plural = _('fechas del evento (legacy)')
class CategoriasEvento(EventCategory):
    class Meta:
        proxy = True
        verbose_name = _('categoria de evento (legacy)')
        verbose_name_plural = _('categorias de evento (legacy)')
class Evento(CityEvent):
    class Meta:
        proxy = True
        verbose_name = _('evento (legacy)')
        verbose_name_plural = _('eventos (legacy)')
class RatingEvento(EventRating):
    class Meta:
        proxy = True
        verbose_name = _('Calificación del Evento (legacy)')
        verbose_name_plural = _('Calificaciones de los Eventos (legacy)')
class EventoExpomundo(WorldExpoEvent):
    class Meta:
        proxy = True
        verbose_name = _('evento expomundo (legacy)')
        verbose_name_plural = _('eventos expomundo (legacy)')
class ReservaEvento(EventReservation):
    class Meta:
        proxy = True
        verbose_name = _('Reserva evento expomundo (legacy)')
        verbose_name_plural = _('Reservas eventos expomundo (legacy)')
class FavoritoEventoExpomundo(WorldExpoFavoriteEvent):
    class Meta:
        proxy = True
        verbose_name = _('Favorito evento expomundo (legacy)')
        verbose_name_plural = _('Favoritos eventos expomundo (legacy)')

__all__ = [
    # Nuevos nombres en inglés
    'EventHour','EventDate','EventCategory','CityEvent','EventRating',
    'WorldExpoEvent','EventReservation','WorldExpoFavoriteEvent',
    # Nombres legacy en español (proxies)
    'HorasEvento','FechasEvento','CategoriasEvento','Evento','RatingEvento',
    'EventoExpomundo','ReservaEvento','FavoritoEventoExpomundo'
]

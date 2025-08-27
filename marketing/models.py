from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import BaseModel  # reutilizamos base central

# ===== Marketing Events =====
EVENT_MODALITY = (
    ('Presencial', _('Presencial')),
    ('Webinar', _('Webinar')),
    ('On-Demand', _('On-Demand')),
)
EVENT_TYPE = (
    ('general', _('General')),
    ('blackfriday', _('Black Friday')),
    ('expo', _('Expo Mundo')),
)
PROMO_TYPES = (
    ('expositor', _('Expositor')),
    ('general', _('General')),
)
class MarketingEvent(BaseModel):
    name = models.CharField(max_length=200, default='', verbose_name=_('Nombre del Evento'))
    code = models.CharField(max_length=200, default='', blank=True, null=True, verbose_name=_('codigo del Evento'))
    event_type = models.CharField(max_length=100, choices=EVENT_TYPE, default='general', blank=True, null=True, verbose_name=_('Tipo de Evento'))
    modality = models.CharField(max_length=50, choices=EVENT_MODALITY, default='', blank=True, null=True, verbose_name=_('Modalidad del Evento'))
    date_start = models.DateField(blank=True, null=True, verbose_name=_('Fecha Inicio Promoción'))
    date_end = models.DateField(blank=True, null=True, verbose_name=_('Fecha Final Promoción'))
    event_date = models.DateField(blank=True, null=True, verbose_name=_('Fecha del Evento'))
    event_time = models.TimeField(blank=True, null=True, verbose_name=_('hora del Evento'))
    most_viewed = models.BooleanField(default=False, verbose_name=_('Más Vistos'))
    description = models.TextField(max_length=500, verbose_name=_('Breve Descripción'))
    place = models.TextField(max_length=250, blank=True, null=True, verbose_name=_('Lugar del Evento'))
    image = models.ForeignKey('infrastructure.models.multimedia.Multimedia', blank=True, null=True, on_delete=models.PROTECT)
    youtube_url = models.URLField(max_length=300, blank=True, null=True, default='', verbose_name=_('URL del video de youtube'))
    page_url = models.URLField(max_length=500, blank=True, null=True, default='', verbose_name=_('URL Pagina'))
    exhibitors = models.ManyToManyField('institutions.Institution', related_name='marketing_events', through='marketing.MarketingEventExhibitor')
    country = models.ForeignKey('geography.Country', blank=True, null=True, on_delete=models.PROTECT, verbose_name=_('País del Evento'))
    city = models.ForeignKey('geography.City', blank=True, null=True, on_delete=models.PROTECT, verbose_name=_('Ciudad del Evento'))
    duration = models.IntegerField(default=60, blank=True, null=True, verbose_name=_('Duración'))
    zoom_webinar_id = models.CharField(max_length=20, null=True, blank=True)
    zoom_webinar_url = models.TextField(null=True, blank=True)
    zoom_webinar_password = models.CharField(max_length=10, null=True, blank=True)
    class Meta:
        db_table = 'eventos_marketing'
        managed = False
        verbose_name = _('Evento Marketing')
        verbose_name_plural = _('Eventos Marketing')
        unique_together = ('event_date', 'event_time', 'modality')

class MarketingEventExhibitor(BaseModel):
    event = models.ForeignKey('marketing.MarketingEvent', on_delete=models.CASCADE)
    institution = models.ForeignKey('institutions.Institution', on_delete=models.CASCADE, related_name='marketing_event_exhibitors')
    webinar_name = models.CharField(max_length=250, default='', verbose_name=_('Nombre del Webinar'))
    description = models.TextField(max_length=500, default='', blank=True, null=True, verbose_name=_('Breve Descripción'))
    exhibitor_name = models.CharField(max_length=250, default='', blank=True, null=True, verbose_name=_('Nombre del Expositor'))
    date = models.DateField(verbose_name=_('Fecha del Webinar'))
    time = models.TimeField(verbose_name=_('hora del Webinar'))
    most_viewed = models.BooleanField(default=False, verbose_name=_('Más Vistos'))
    image = models.FileField(max_length=200, blank=True, null=True, upload_to='Expositores_eventos', verbose_name=_('Imagen'))
    youtube_url = models.URLField(max_length=300, blank=True, null=True, default='', verbose_name=_('URL del video de youtube'))
    duration = models.IntegerField(default=60, verbose_name=_('Duración'))
    zoom_webinar_id = models.CharField(max_length=20, null=True, blank=True)
    zoom_webinar_url = models.TextField(null=True, blank=True)
    zoom_webinar_password = models.CharField(max_length=10, null=True, blank=True)
    facebook_event = models.CharField(max_length=50, null=True, blank=True, default='', verbose_name=_('Evento Facebook'))
    class Meta:
        db_table = 'expositores_eventos'
        managed = False
        get_latest_by = 'id'
        unique_together = ('institution', 'date', 'time')
        verbose_name = _('Expositor Evento Marketing')
        verbose_name_plural = _('Expositores Eventos Marketing')

class MarketingEventUser(BaseModel):
    user = models.ForeignKey('core.User', null=True, blank=True, default=0, on_delete=models.PROTECT)
    event = models.ForeignKey('marketing.MarketingEvent', null=True, blank=True, default=0, on_delete=models.CASCADE)
    exhibitor_event = models.ForeignKey('marketing.MarketingEventExhibitor', related_name='event_user_exhibitors', null=True, blank=True, on_delete=models.CASCADE)
    zoom_webinar_url = models.TextField(null=True, blank=True)
    campus = models.ForeignKey('institutions.Campus', null=True, blank=True, default=0, on_delete=models.PROTECT)
    student_session = models.BooleanField(_('EventosProximos'), default=False)
    influencer = models.CharField(max_length=250, null=True, blank=True, default='', verbose_name=_('Influencer'))
    class Meta:
        db_table = 'usuario_evento'
        managed = False
        verbose_name = _('Usuario de Evento Zoom')
        verbose_name_plural = _('Usuarios de Eventos Zoom')


class MarketingEventPromotionCounter(BaseModel):
    user = models.ForeignKey('core.User', null=True, blank=True, default=0, on_delete=models.PROTECT)
    event = models.IntegerField(default=0, verbose_name=_('Evento Asociado'))
    time_marker = models.CharField(max_length=10, default='', verbose_name=_('tiempo en el video'))
    event_type = models.CharField(max_length=50, choices=PROMO_TYPES)
    class Meta:
        db_table = 'usuario_promiconales_contador'
        managed = False
        verbose_name = _('Contador Evento Marketing Promoción')
        verbose_name_plural = _('Contadores Eventos Marketing Promoción')
TYPES_PROMOCODE = (
    ('C', _('EduSuperiorCanada')),
    ('S', _('LCSheryl')),
    ('M', _('OnTracktoPR in Montreal')),
    ('V', _('VENTEACANADA')),
    ('F', _('InglésFrancésCanadá')),
    ('E', _('DestinosEstudiayTrabaja')),
    ('R', _('TuInglesDaRisa')),
    ('A', _('GISMA')),
    ('P', _('EmpaqueLC')),
    ('Y', _('YoSoyRafaLC')),
    ('N', _('NC TORONTO(NC2022)'))
)
class PromoCode(BaseModel):
    nombre = models.CharField(max_length=60, blank=False, null=False, verbose_name=_('Nombre'))
    apellido = models.CharField(max_length=60, blank=False, null=False, verbose_name=_('Apellido'))
    correo = models.CharField(max_length=60, blank=False,null=False,verbose_name=_('Correo Electrónico'))
    activo = models.BooleanField(default=False)
    tipo = models.CharField(max_length=1, blank=False, null=False, choices=TYPES_PROMOCODE)
    codigo = models.CharField(max_length=15, null=True, blank=True, verbose_name=_('Codigo'))
    codigo_promocional = models.CharField(max_length=15, null=True, blank=True, verbose_name=_('Codigo'))
    nivel_estudio = models.CharField(max_length=20, null=True, blank=True, verbose_name=_('Nivel de Estudio'))
    experiencia_laboral = models.CharField(max_length=20, null=True, blank=True, verbose_name=_('Experiencia Laboral'))
    telefono_contacto = models.CharField(max_length=20, null=True, blank=True, verbose_name=_('Teléfono del Contacto'))
    fecha_creacion = models.DateTimeField(auto_now_add=True, editable=False, verbose_name=_('Fecha de Creación'))

    class Meta:
        db_table = 'promo_code'
        verbose_name = _('Promo code')
        verbose_name_plural = _('Promo codes')

class FindOut(BaseModel):
    nombre = models.CharField(max_length=100, null=False, blank=False, verbose_name=_('¿Como te enteraste de LC?'))

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'enterarse'
        managed = False
        verbose_name = _('Enterarse')
        verbose_name_plural = _('Enterarse')

class Webinar(BaseModel):
    nombre = models.CharField(max_length=100, null=False, blank=False, default='', verbose_name=_('Nombre'))
    pais = models.ForeignKey('geography.Country', null=True, blank=False, default=None, on_delete=models.PROTECT, verbose_name=_('Pais'))
    fecha = models.DateField(null=True, blank=True, verbose_name=_('Fecha'))
    hora = models.CharField(max_length=40, null=False, blank=False, default='', verbose_name=_('Hora'))
    codigo = models.CharField(max_length=100, null=True, blank=False)

    class Meta:
        db_table = 'webinar'
        verbose_name = _('Webinar')
        verbose_name_plural = _('Webinars')

class UserWebinar(BaseModel):
    webinar = models.ForeignKey(Webinar, on_delete=models.CASCADE, default=None,null=True)
    nombre = models.CharField(max_length=100, null=False, blank=False, default='', verbose_name=_('Nombre'))
    apellido = models.CharField( max_length=100, null=True, blank=True, verbose_name=_('Apellido'))
    email = models.EmailField(max_length=80, null=False, blank=False, default='', verbose_name=_('Correo Electronico'))
    pais_origen = models.ForeignKey('geography.Country', null=True, blank=False, related_name='origen_webinar', default=None,  on_delete=models.PROTECT, verbose_name=_('Pais de Origen'))
    nacimiento = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Nacimiento'))
    telefono = models.CharField( max_length=20, null=True, blank=True, verbose_name=_('Teléfono'))

    class Meta:
        db_table = 'usuario_webinar'
        verbose_name = _('Usuario Webinar')
        verbose_name_plural = _('Usuarios Webinars')

class Influencer(BaseModel):
    id = models.CharField(max_length=3, primary_key=True, verbose_name=_('Codigo influencer'))
    nombre = models.CharField(max_length=100, null=False, blank=False, verbose_name=_('Nombre del influencer'))

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'influencer'
        verbose_name = _('influencer LC')
        verbose_name_plural = _('influencer LC')

# Alias legacy
class UsuarioWebinar(UserWebinar):
    class Meta:
        proxy = True
        verbose_name = _('Usuario Webinar (legacy)')
        verbose_name_plural = _('Usuarios Webinars (legacy)')

class Enterarse(FindOut):
    class Meta:
        proxy = True
        verbose_name = _('Enterarse (legacy)')
        verbose_name_plural = _('Enterarse (legacy)')

# ===== Proxies legacy (compatibilidad nombres en español) =====
class EventosMarketing(MarketingEvent):
    class Meta:
        proxy = True
        verbose_name = _('Evento Marketing (legacy)')
        verbose_name_plural = _('Eventos Marketing (legacy)')

class ExpositoresEventosMarketing(MarketingEventExhibitor):
    class Meta:
        proxy = True
        verbose_name = _('Expositor Evento Marketing (legacy)')
        verbose_name_plural = _('Expositores Eventos Marketing (legacy)')

class UsuariosEventos(MarketingEventUser):
    class Meta:
        proxy = True
        verbose_name = _('Usuario Evento (legacy)')
        verbose_name_plural = _('Usuarios Evento (legacy)')

class ContadorEventosPromocionales(MarketingEventPromotionCounter):
    class Meta:
        proxy = True
        verbose_name = _('Contador Evento Promoción (legacy)')
        verbose_name_plural = _('Contadores Evento Promoción (legacy)')

__all__ = [
    'MarketingEvent','MarketingEventExhibitor','MarketingEventUser','MarketingEventPromotionCounter',
    'EventosMarketing','ExpositoresEventosMarketing','UsuariosEventos','ContadorEventosPromocionales',
    'FindOut','Enterarse'
]

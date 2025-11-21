from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import BaseModel
from share.choices.marketing import EVENT_TYPE, EVENT_MODALITY, PROMO_TYPES, TYPES_PROMOCODE


class MarketingEvent(BaseModel):
    nombre = models.CharField(max_length=200, default='', verbose_name=_('Nombre del Evento'))
    tipo = models.CharField(max_length=200, default='', blank=True, null=True, verbose_name=_('codigo del Evento'))
    tipo_evento = models.CharField(max_length=100, choices=EVENT_TYPE, default='general', blank=True, null=True, verbose_name=_('Tipo de Evento'))
    modalidad = models.CharField(max_length=50, choices=EVENT_MODALITY, default='', blank=True, null=True, verbose_name=_('Modalidad del Evento'))
    fecha_inicio = models.DateField(blank=True, null=True, verbose_name=_('Fecha Inicio Promoción'))
    fecha_fin = models.DateField(blank=True, null=True, verbose_name=_('Fecha Final Promoción'))
    fecha_evento = models.DateField(blank=True, null=True, verbose_name=_('Fecha del Evento'))
    hora_evento = models.TimeField(blank=True, null=True, verbose_name=_('hora del Evento'))
    mas_visto = models.BooleanField(default=False, verbose_name=_('Más Vistos'))
    descripcion = models.TextField(max_length=500, verbose_name=_('Breve Descripción'))
    lugar_evento = models.TextField(max_length=250, blank=True, null=True, verbose_name=_('Lugar del Evento'))
    imagen = models.ForeignKey('media.Multimedia', blank=True, null=True, on_delete=models.PROTECT, related_name='marketing_event_image', verbose_name=_('Imagen del Evento'))
    url_enlace = models.URLField(max_length=300, blank=True, null=True, default='', verbose_name=_('URL del video de youtube'))
    ruta = models.URLField(max_length=500, blank=True, null=True, default='', verbose_name=_('URL Pagina'))
    expositores = models.ManyToManyField('institutions.Institution', related_name='marketing_events_exhibitor', through='MarketingEventExhibitor')
    pais = models.ForeignKey('geography.Countries', blank=True, null=True, on_delete=models.PROTECT, verbose_name=_('País del Evento'), related_name='marketing_event_country')
    ciudad = models.ForeignKey('geography.Cities', blank=True, null=True, on_delete=models.PROTECT, verbose_name=_('Ciudad del Evento'), related_name='marketing_event_city')
    duracion = models.IntegerField(default=60, blank=True, null=True, verbose_name=_('Duración'))
    zoom_webinar_id = models.CharField(max_length=20, null=True, blank=True)
    zoom_webinar_url = models.TextField(null=True, blank=True)
    zoom_webinar_password = models.CharField(max_length=10, null=True, blank=True)
    class Meta:
        db_table = 'eventos_marketing'
        verbose_name = _('Evento Marketing')
        verbose_name_plural = _('Eventos Marketing')
        unique_together = ('fecha_evento', 'hora_evento', 'modalidad')

class MarketingEventExhibitor(BaseModel):
    eventos_marketing = models.ForeignKey('MarketingEvent', on_delete=models.CASCADE, related_name='marketing_event_exhibitors_eventos_marketing')
    institucion = models.ForeignKey('institutions.Institution', on_delete=models.CASCADE, related_name='marketing_event_exhibitors_institucion')
    nombre_webinar = models.CharField(max_length=250, default='', verbose_name=_('Nombre del Webinar'))
    descripcion = models.TextField(max_length=500, default='', blank=True, null=True, verbose_name=_('Breve Descripción'))
    nombre_expositor = models.CharField(max_length=250, default='', blank=True, null=True, verbose_name=_('Nombre del Expositor'))
    fecha = models.DateField(verbose_name=_('Fecha del Webinar'))
    hora = models.TimeField(verbose_name=_('hora del Webinar'))
    mas_visto = models.BooleanField(default=False, verbose_name=_('Más Vistos'))
    imagen = models.FileField(max_length=200, blank=True, null=True, upload_to='Expositores_eventos', verbose_name=_('Imagen'))
    url_enlace = models.URLField(max_length=300, blank=True, null=True, default='', verbose_name=_('URL del video de youtube'))
    duracion = models.IntegerField(default=60, verbose_name=_('Duración'))
    zoom_webinar_id = models.CharField(max_length=20, null=True, blank=True)
    zoom_webinar_url = models.TextField(null=True, blank=True)
    zoom_webinar_password = models.CharField(max_length=10, null=True, blank=True)
    evento_facebook = models.CharField(max_length=50, null=True, blank=True, default='', verbose_name=_('Evento Facebook'))

    class Meta:
        db_table = 'expositores_eventos'
        verbose_name = _('Expositor Evento Marketing Zoom')
        verbose_name_plural = _('Expositores Eventos Marketing Zoom')
        get_latest_by = 'id'
        unique_together = ('institucion', 'fecha', 'hora')

class MarketingEventUser(BaseModel):
    usuario = models.ForeignKey('core.User', null=True, blank=True, default=0, on_delete=models.PROTECT, related_name='marketing_event_user_user')
    evento = models.ForeignKey('MarketingEvent', null=True, blank=True, default=0, on_delete=models.CASCADE, related_name='marketing_event_user_events')
    evento_expositor = models.ForeignKey('MarketingEventExhibitor', related_name='marketing_event_user_event_exhibitors', null=True, blank=True, on_delete=models.CASCADE)
    zoom_webinar_url = models.TextField(null=True, blank=True)
    escuela = models.ForeignKey('institutions.Campus', null=True, blank=True, default=0, on_delete=models.PROTECT)
    sesion_estdiante = models.BooleanField(_('EventosProximos'), default=False)
    influencer = models.CharField(max_length=250, null=True, blank=True, default='', verbose_name=_('Influencer'))
    recordatorio_enviado = models.BooleanField(_('Recordatorio enviado'), default=False)

    class Meta:
        db_table = 'usuario_evento'
        verbose_name = _('Usuario de Evento Zoom')
        verbose_name_plural = _('Usuarios de Eventos Zoom')

class MarketingEventPromotionCounter(BaseModel):
    usuario = models.ForeignKey('core.User', null=True, blank=True, default=0, on_delete=models.PROTECT, related_name='event_promotion_counter_user')
    evento = models.IntegerField(default=0, verbose_name=_('Evento Asociado'))
    tiempo = models.CharField(max_length=10, default='', verbose_name=_('tiempo en el video'))
    tipo_evento = models.CharField(max_length=50, choices=PROMO_TYPES)

    class Meta:
        db_table = 'usuario_promiconales_contador'
        verbose_name = _('Contador Evento Marketing Promoción')
        verbose_name_plural = _('Contadores Eventos Marketing Promoción')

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
        verbose_name = _('Enterarse')
        verbose_name_plural = _('Enterarse')

class Webinar(BaseModel):
    nombre = models.CharField(max_length=100, default='', verbose_name=_('Nombre'))
    pais = models.ForeignKey('geography.Countries', null=True, default=None, on_delete=models.PROTECT, verbose_name=_('Pais'), related_name='webinar_country')
    fecha = models.DateField(null=True, blank=True, verbose_name=_('Fecha'))
    hora = models.CharField(max_length=40, default='', verbose_name=_('Hora'))
    codigo = models.CharField(max_length=100, null=True)

    class Meta:
        db_table = 'webinar'
        verbose_name = _('Webinar')
        verbose_name_plural = _('Webinars')

class UserWebinar(BaseModel):
    webinar = models.ForeignKey('Webinar', on_delete=models.PROTECT, related_name='user_webinar_webinar', default=None,null=True)
    nombre = models.CharField(max_length=100, default='', verbose_name=_('Nombre'))
    apellido = models.CharField( max_length=100, null=True, blank=True, verbose_name=_('Apellido'))
    email = models.EmailField(max_length=80, default='', verbose_name=_('Correo Electronico'))
    pais_origen = models.ForeignKey('geography.Countries', null=True, related_name='user_webinar_pais_origen', default=None,  on_delete=models.PROTECT, verbose_name=_('Pais de Origen'))
    nacimiento = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Nacimiento'))
    telefono = models.CharField( max_length=20, null=True, blank=True, verbose_name=_('Teléfono'))

    class Meta:
        db_table = 'usuario_webinar'
        verbose_name = _('Usuario Webinar')
        verbose_name_plural = _('Usuarios Webinars')

class Influencer(BaseModel):
    id = models.CharField(max_length=3, primary_key=True, verbose_name=_('Codigo influencer'))
    nombre = models.CharField(max_length=100, verbose_name=_('Nombre del influencer'))

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'influencer'
        verbose_name = _('influencer de LC')
        verbose_name_plural = _('influencer de LC')

class LandingStudent(BaseModel):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100, null=True, blank=True)
    email = models.EmailField(max_length=80)
    pais_origen = models.ForeignKey('geography.Countries', null=True, blank=True, on_delete=models.PROTECT, related_name='landing_nationality')
    ciudad = models.ForeignKey('geography.Cities', null=True, blank=True, on_delete=models.PROTECT)
    telefono_movil = models.CharField(max_length=20, null=True, blank=True)
    origen = models.CharField(max_length=50, default='Normal')

    class Meta:
        db_table = 'usuario_estudiante_landings'
        verbose_name = _('Estudiante Landing')
        verbose_name_plural = _('Estudiantes Landing')
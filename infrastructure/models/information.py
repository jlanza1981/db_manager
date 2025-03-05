from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.promoCode import PromoCode
from infrastructure.models.academicLevels import NivelesAcademicos
from infrastructure.models.baseModel import Modelo
from infrastructure.models.categories import Categorias
from infrastructure.models.citys import Ciudades
from infrastructure.models.countries import Paises
from infrastructure.models.findOut import Enterarse
from infrastructure.models.payStudies import PagarEstudio
from infrastructure.models.scheduleContact import HorarioContacto
from infrastructure.models.users import Usuarios
ESTADO_CIVIL_CHOICES = (
    ('CASADO', _('CASADO')),
    ('DIVORCIADO', _('DIVORCIADO')),
    ('SEPARADO', _('SEPARADO')),
    ('SOLTERO', _('SOLTERO')),
    ('VIUDO', _('VIUDO'))
)
VISA_CHOICES = (
    ('si', _('SI')),
    ('no', _('NO'))
)
LOGRADO_CHOICES = (
    ('', _('Seleccione')),('Graduado', _('GRADUADO')),
    ('Estudiando', _('ESTUDIANDO')),
    ('Otro', _('OTRO'))
)
TRABAJANDO_CHOICES = (
    ('', _('Seleccione')),('si', _('SI')),
    ('no', _('NO'))
)
GENERO_CHOICES = (
    ('', _('Seleccione')),
    ('Hombre', _('Hombre')),
    ('Mujer', _('Mujer'))
)
PAGAR_ESTUDIOS_CHOICES = (
    ('', _('Seleccione')),
    ('Ahorros-Personales', _('Ahorros personales')),
     ('Apoyo familiar', _('Apoyo familiar')),
     ('Credito', _('Crédito de un banco'))
)
NIVELES_ACADEMICOS = (
    (_('SECUNDARIA'), _('Bachillerato / Preparatoria')),
    (_('UNIVERSITARIO'), _('Pregrado / Licenciatura')),
    (_('POSTGRADO'), _('Postgrado / Maestría'))
)
NIVELES_INGLES = (
    (_('C1-C2'), _('Avanzado')),
    (_('B1'), _('Intermedio')),
    (_('B2'), _('Intermedio / Avanzado')),
    (_('A1'), _('Principiante')),
    (_('A2'), _('Principiante / Intermedio')),
)
ESTADOS = (
        ('', _('Seleccione')),
        ('S', _('Asignado')),
        ('R', _('Rechazado')),
        ('P', _('Pendiente')),
        ('C', _('Cerrado'))
    )
credencial = (
    (_(''), _('Seleccione')),
    (_('Diplomado de 2 años'), _('Diploma de 2 años')),
    (_('Diploma Avanzado 3 años'), _('Diploma Avanzado 3 años')),
    (_('Licenciaturas'), _(' Licenciaturas')),
    (_('Postgrados y/o Maestrías'), _('Postgrados y/o Maestrías'))
)
HORARIO_CONTACTO = (
    ('', _('Seleccione')),
    ('Email', _('Email')),
    ('Llamada Teléfonica', _('Llamada Teléfonica')),
    ('Whatsapp', _('Whatsapp'))
)
VIAJARA = (
    ('', _('Seleccione')),
    ('Lo antes posible', _('Lo antes posible')),
    ('Antes de un año', _('Antes de un año')),
    ('Después de un año', _('Después de un año')),
    ('No tengo planes específicos de viaje', _('No tengo planes específicos de viaje'))
)

class Informacion(Modelo):
    nombre = models.CharField(max_length=100, null=True, blank=True, verbose_name=_('Nombre'))
    apellido = models.CharField(max_length=100, null=True, blank=True, verbose_name=_('Apellido'))
    telefono = models.CharField(max_length=50, null=True, blank=True, verbose_name=_('Numero de Teléfono'))
    email = models.EmailField(db_index=True, max_length=80, null=True, blank=True,verbose_name=_('Correo Electronico'))
    direccion = models.TextField(null=True, blank=True, verbose_name=_('Dirección'))
    pais = models.ForeignKey(Paises, null=True, blank=True, on_delete=models.PROTECT)
    pais_nacimiento = models.ForeignKey(Paises, null=True, blank=True, on_delete=models.PROTECT, related_name='pais_nacimiento', verbose_name=_('Nacionalidad'))
    ciudad = models.ForeignKey(Ciudades,null=True, blank=True, on_delete=models.PROTECT)
    pais_destino = models.ForeignKey(Paises, null=True, blank=False, related_name='pais_destino', default=0, on_delete=models.PROTECT, verbose_name=_('¿Destino de interés?'))
    ciudad_destino = models.ForeignKey(Ciudades, related_name='ciudad_destino', null=True, blank=True, default=0, on_delete=models.PROTECT)
    usuario = models.ForeignKey(Usuarios, on_delete=models.CASCADE, blank=False, null=True)
    descripcion = models.TextField(null=True, blank=True, default='', verbose_name=_('Descripción'))
    fecha_inicio_programa = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    fecha_fin_programa = models.DateField(null=True, blank=True, verbose_name=_('Fecha Final'))
    fecha_nacimiento = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Nacimiento'))
    categoria = models.ManyToManyField(Categorias)
    subcategoria = models.ForeignKey(Categorias, null=True, blank=True, on_delete=models.CASCADE, related_name="subcategoria")
    enterarse_citas = models.ForeignKey(Enterarse, null=True, blank=True, on_delete=models.PROTECT)
    respondido = models.BooleanField(blank=True, default=False, verbose_name=_('Respondido'))
    promo_code = models.CharField(max_length=15, null=True, blank=True,default="", verbose_name=_('Promo Code'))
    landing = models.CharField(max_length=50, null=True, blank=True, default="", verbose_name=_('Landing'))
    nivel_academico = models.CharField(max_length=80, null=True, blank=True, default="", choices=NIVELES_ACADEMICOS, verbose_name=_('Nivel académico'))
    alcanzado = models.CharField(max_length=20, default="", null=True, blank=True, choices=LOGRADO_CHOICES, verbose_name=_('Estatus del Nivel académico'))
    estudia_actualmente = models.BooleanField(default=False, null=True, blank=True, verbose_name=_('Estudia actualmente'))
    titulo_obtenido = models.CharField(max_length=80, null=True, blank=True, verbose_name=_('Título obtenido'))
    nivel_ingles = models.CharField(max_length=5, default="", null=True, blank=True, choices=NIVELES_INGLES, verbose_name=_('Nivel de ingles'))
    donde = models.CharField(max_length=80, null=True, blank=True, verbose_name=_('¿Donde?'))
    estado_civil = models.CharField(max_length=80,null=True, blank=True, default="", choices=ESTADO_CIVIL_CHOICES, verbose_name=_('Estado Civil'))
    visa = models.CharField(
        max_length=2,
        null=True,
        blank=True,
        default="",
        choices=VISA_CHOICES,
        verbose_name=_('Visa'))
    trabajas = models.CharField(
        max_length=2,
        null=True,
        blank=True,
        default="",
        choices=TRABAJANDO_CHOICES,
        verbose_name=_('¿Actualemnte te encuentras tabajando?'))
    genero = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        default="",
        choices=GENERO_CHOICES,
        verbose_name=_('Sexo'))
    pagar_estudios = models.CharField(
        max_length=80,
        null=True,
        blank=True,
        default="",
        choices=PAGAR_ESTUDIOS_CHOICES,
        verbose_name=_('¿Como piensas pagar tus estudios?'))
    horario_contacto = models.CharField(max_length=200, null=True, blank=True, default="", choices=HORARIO_CONTACTO, verbose_name=_('¿Cuál medio prefieres para que te contacten?'))
    origen_lead = models.CharField(max_length=50, null=False, blank=False, default="Website", verbose_name=_('Origen del Lead'))
    estatus = models.CharField(max_length=1, choices=ESTADOS, default='P', verbose_name=_('Estatus'))
    credencial = models.CharField(max_length=100, choices=credencial, null=True, blank=True, default='', verbose_name=_('Credencial'))
    mes_inicio = models.CharField(max_length=25, default='', null=True, blank=True, verbose_name=_('Mes'))
    ano_inicio = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Año'))
    tiempo_estudio = models.IntegerField(default=0, null=True, blank=True, verbose_name=_('Tiempo de Estudio (Semanas)'))
    viajara = models.CharField(max_length=200, null=True, blank=True, default="", choices=VIAJARA, verbose_name=_('¿Cuándo tienes planeado viajar?'))
    institucion = models.IntegerField(default=0, null=True, blank=True, verbose_name=_('Áreas Académicas'))
    id_niveles_academicos = models.ForeignKey(NivelesAcademicos, null=True, blank=True, on_delete=models.SET_NULL)
    id_pagar_estudios = models.ForeignKey(PagarEstudio, null=True, blank=True, on_delete=models.SET_NULL)
    id_horario_contacto = models.ForeignKey(HorarioContacto, null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        return self.pais_destino.pais


    def save(self, *args, **kwargs):
        if self.promo_code != '' and self.promo_code is not None:
            promo_code = PromoCode.objects.filter(codigo=self.promo_code)
            if promo_code.exists():
                self.landing = promo_code.first().get_tipo_display()
        super(Informacion, self).save(*args, **kwargs)

    class Meta:
        db_table = 'informacion'
        verbose_name = _('Información')
        verbose_name_plural = _('Informaciones')
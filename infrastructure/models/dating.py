from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.promoCode import PromoCode
from infrastructure.models.baseModel import Modelo
from infrastructure.models.categories import Categorias
from infrastructure.models.citys import Ciudades
from infrastructure.models.countries import Paises
from infrastructure.models.findOut import Enterarse
from infrastructure.models.scheduleContact import HorarioContacto
from infrastructure.models.users import Usuarios


class Citas(Modelo):
    ESTADOS = ( ('', _('Seleccione')),
        ('S', _('Asignado')),
        ('R', _('Rechazado')),
        ('P', _('Pendiente')),
        ('C', _('Cerrado'))
    )
    credencial = ((_(''), _('Seleccione')),
                  (_('Diplomado de 2 años'), _('Diploma de 2 años')),
                  (_('Diploma Avanzado 3 años'), _('Diploma Avanzado 3 años')),
                  (_('Licenciaturas'), _(' Licenciaturas')),
                  (_('Postgrados y/o Maestrías'), _('Postgrados y/o Maestrías')))
    HORARIO_CONTACTO = (('', _('Seleccione')),
                        ('Email', _('Email')),
                        ('Llamada Teléfonica', _('Llamada Teléfonica')),
                        ('Whatsapp', _('Whatsapp')))
    VIAJARA = (('', _('Seleccione')),
                        ('Lo antes posible', _('Lo antes posible')),
                        ('Antes de un año', _('Antes de un año')),
                        ('Después de un año', _('Después de un año')),
                        ('No tengo planes específicos de viaje', _('No tengo planes específicos de viaje'))
                    )

    usuario = models.ForeignKey(Usuarios, on_delete=models.CASCADE, blank=False, null=True)
    pais_destino = models.ForeignKey(Paises, null=False, blank=False, related_name='pais_destino_cita', default=0, on_delete=models.PROTECT)
    ciudad_destino = models.ForeignKey(Ciudades, related_name='ciudad_destino_cita', null=True, blank=True, default=0, on_delete=models.PROTECT)
    descripcion = models.TextField(null=False, blank=False, default="", verbose_name=_('Descripción'))
    fecha_inicio_programa = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    fecha_fin_programa = models.DateField(null=True, blank=True, verbose_name=_('Fecha Final'))
    categoria = models.ManyToManyField(Categorias)
    subcategoria = models.ForeignKey(Categorias, null=True, blank=True, on_delete=models.PROTECT, related_name="subcategoria_cita")
    estatus = models.CharField(max_length=1, choices=ESTADOS, default='P', verbose_name=_('Estatus'))
    credencial = models.CharField(max_length=100, choices=credencial, null=True, blank=True, default='', verbose_name=_('Credencial'))
    evento = models.CharField(max_length=200, null=True, blank=True, default='',   verbose_name=_('webinar'))
    mes_inicio = models.CharField(max_length=25,  default='', null=True, blank=True, verbose_name=_('Mes'))
    ano_inicio = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Año'))
    tiempo_estudio = models.IntegerField(default=0, null=True, blank=True, verbose_name=_('Tiempo de Estudio (Semanas)'))
    enterarse_citas = models.ForeignKey(Enterarse, null=True, blank=True, on_delete=models.PROTECT)
    horario_contacto = models.CharField(max_length=200, null=True, blank=True, default="", choices=HORARIO_CONTACTO, verbose_name=_('¿Cuál medio prefieres para que te contacten?'))
    viajara = models.CharField(max_length=200, null=True, blank=True, default="", choices=VIAJARA, verbose_name=_('¿Cuándo tienes planeado viajar?'))
    institucion = models.IntegerField(default=0, null=True, blank=True, verbose_name=_('Áreas Académicas'))
    id_horario_contacto = models.ForeignKey(HorarioContacto, null=True, blank=True, on_delete=models.SET_NULL)
    origen_lead = models.CharField(max_length=50, null=False, blank=False, default="Website", verbose_name=_('Origen del Lead'))
    promo_code = models.CharField(max_length=15, null=True, blank=True, default="", verbose_name=_('Promo Code'))
    landing = models.CharField(max_length=50, null=True, blank=True, default="", verbose_name=_('Landing'))

    def __str__(self):
        return self.subcategoria.nombre

    def save(self, *args, **kwargs):
        if self.promo_code != '' and self.promo_code is not None:
            promo_code = PromoCode.objects.filter(codigo=self.promo_code)
            if promo_code.exists():
                self.landing = promo_code.first().get_tipo_display()
        super(Citas, self).save(*args, **kwargs)

    class Meta:
        db_table = 'citas'
        verbose_name = _('Cita Agendada')
        verbose_name_plural = _('Citas Agendadas')
from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.budgets import Presupuestos
from infrastructure.models.payStudies import PagarEstudio
from infrastructure.models.scheduleContact import HorarioContacto
from infrastructure.models.users import Usuarios
VISA_CHOICES = (
    ('si', _('SI')),
    ('no', _('NO'))
)
TARJETA_CHOICES = (
    ('', _('Seleccione')),
    ('si', _('SI')),
    ('no', _('NO'))
)
OPCIONES_TARJETA_CHOICES = (
    ('', _('Seleccione')),
    ('A través de mi representante o familiar', _('A través de mi representante o familiar')),
    ('A través de una institución ﬁnanciera o prestamista', _('A través de una institución ﬁnanciera o prestamista')),
     ('Ninguna', _('Ninguna')),
     ('Personal', _('Personal'))
)
HORARIO_CONTACTO = (
    ('', _('Seleccione')),
    ('Email', _('Email')),
   ('Llamada Teléfonica', _('Llamada Teléfonica')),
    ('Whatsapp',_('Whatsapp'))
)
PAGAR_ESTUDIOS_CHOICES = (
    ('', _('Seleccione')),
    ('Ahorros-Personales', _('Ahorros personales')),
     ('Apoyo familiar', _('Apoyo familiar')),
     ('Credito', _('Crédito bancario'))
)
PRESUPUESTO_ESTUDIOS_CHOICES = (
    ('', _('Seleccione')),('Hasta US $7,000.00', _('Hasta US $7,000.00')),
     ('Desde US $7,000.00 a US $12,000.00', _('Desde US $7,000.00 a US $12,000.00')),
     ('Desde US $12,000.00 a US $20,000.00', _('Desde US $12,000.00 a US $20,000.00')),
     ('Desde US $20,000.00 US $25,000.00', _('Desde US $20,000.00 US $25,000.00')),
     ('Desde US $25,000.00 o más', _('Desde US $25,000.00 o más'))
)


class UsuarioInformacionFinanciera(Modelo):

    usuario = models.ForeignKey(Usuarios, null=True, blank=True, default=0, on_delete=models.SET_NULL)
    visa = models.CharField(
        max_length=2,
        null=True,
        blank=True,
        default="",
        choices=VISA_CHOICES,
        verbose_name=_(' ¿Cuentas con visa vigente? '))
    tarjeta_credito = models.CharField(
        max_length=2,
        null=True,
        blank=True,
        default="",
        choices=TARJETA_CHOICES,
        verbose_name=_('¿Cuentas con tarjeta de crédito internacional?'))
    opciones_tarjeta_credito = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        default="",
        choices=OPCIONES_TARJETA_CHOICES,
        verbose_name=_('¿Cual?'))
    pagar_estudios = models.CharField(max_length=150, null=True, blank=True, default="", choices=PAGAR_ESTUDIOS_CHOICES, verbose_name=_('¿Como piensas pagar tus estudios?'))
    presupuesto_estudios = models.CharField(max_length=255, null=True, blank=True, default="", choices=PRESUPUESTO_ESTUDIOS_CHOICES, verbose_name=_('¿Cuál de estos presupuesto se adapta a sus posibilidades?'))
    horario_contacto = models.CharField(max_length=200, null=True, blank=True, default="", choices=HORARIO_CONTACTO, verbose_name=_('¿Cuál medio prefieres para que te contacten?'))
    id_pagar_estudios = models.ForeignKey(PagarEstudio, null=True, blank=True, on_delete=models.SET_NULL)
    id_presupuesto_estudios = models.ForeignKey(Presupuestos, null=True, blank=True, on_delete=models.SET_NULL)
    id_horario_contacto = models.ForeignKey(HorarioContacto, null=True, blank=True, on_delete=models.SET_NULL)

    class Meta:
        db_table = 'usuario_informacion_finaciera'
        verbose_name = _('Información Financiera del Usuario')
        verbose_name_plural = _('Informaciones Financiera del Usuario')
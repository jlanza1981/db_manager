from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.countries import Paises

ESTATUS_CHOICES = (
    ('P', _('Pendiente')), ('A', _('Aprobado')),
    ('R', _('Reprobado')), ('I', _('Inactivo'))
)

class CitaConsultaAcademica(Modelo):
    nombre = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Nombre'))
    apellido = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Apellido'))
    email = models.EmailField(
        max_length=80,
        null=False,
        blank=False,
        default='',
        verbose_name=_('Correo Electronico'))
    telefono = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        verbose_name=_('Numero de Teléfono'))
    estatus = models.CharField(
        choices=ESTATUS_CHOICES,
        default='P',
        max_length=1,
        null=True,
        blank=True,
        verbose_name=_('Estatus'))
    motivo = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción'))
    pais = models.ForeignKey(
        Paises, null=False, blank=False, on_delete=models.PROTECT)
    respondido = models.BooleanField(
        blank=True, default=False, verbose_name=_('Respondido'))

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'citas_consulta_academica'
        verbose_name = _('Cita para Consulta Académica')
        verbose_name_plural = _('Citas para Consultas Académicas')
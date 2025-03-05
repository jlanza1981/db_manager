from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.baseModel import Modelo
from infrastructure.models.citys import Ciudades
from infrastructure.models.countries import Paises
from infrastructure.models.employmentOpportunityPositions import CargosOportunidadEmpleo
from infrastructure.models.findOut import Enterarse

GENERO_CHOICES = (
    ('m', _('Masculino')),
    ('f', _('Femenino')),
)
ESTATUS_CHOICES = (
    ('P', _('Pendiente')),
    ('A', _('Aprobado')),
    ('R', _('Reprobado')),
    ('I', _('Inactivo'))
)


class OportunidadEmpleoPostulados(Modelo):
    def rename_foto(self, filename):
        return path_and_rename("oportunidad_empleo_postulados", filename)

    nombre = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Nombre'))
    apellido = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Apellido'))
    fecha_nacimiento = models.DateField(
        null=True, blank=True, verbose_name=_('Fecha de Nacimiento'))
    genero = models.CharField(
        choices=GENERO_CHOICES,
        max_length=1,
        null=True,
        blank=True,
        verbose_name=_('Género'))
    estatus = models.CharField(
        choices=ESTATUS_CHOICES,
        default='P',
        max_length=1,
        null=True,
        blank=True,
        verbose_name=_('Estatus'))
    telefono = models.CharField(
        max_length=20, null=False, blank=False, verbose_name=_('Teléfono'))
    email = models.EmailField(
        max_length=80,
        null=False,
        blank=False,
        db_index=True,
        ## para que se puedan postular a mas de un cargo
        #unique=True,
        verbose_name=_('Correo'))
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción'))
    direccion = models.TextField(
        null=False, blank=False, verbose_name=_('Direccion'))
    curriculum = models.FileField(
        max_length=200,
        null=True,
        blank=True,
        upload_to=rename_foto,
        verbose_name=_('PDF'))
    pais = models.ForeignKey(
        Paises, null=False, blank=False, on_delete=models.PROTECT)
    ciudad = models.ForeignKey(Ciudades, on_delete=models.PROTECT)
    enterarse = models.ForeignKey(
        Enterarse, null=False, blank=False, on_delete=models.PROTECT)
    cargo = models.ForeignKey(
        CargosOportunidadEmpleo,
        null=False,
        blank=False,
        on_delete=models.PROTECT)
    respondido = models.BooleanField(
        blank=True, default=False, verbose_name=_('Respondido'))

    def __str__(self):
        return self.descripcion


    class Meta:
        db_table = 'oportunidad_empleo_postulados'
        verbose_name = _('Oportunidad de Empleo Postulados')
        verbose_name_plural = _('Oportunidades de Empleos Postulados')
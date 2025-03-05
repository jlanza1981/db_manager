from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.calendarOfInstitution import InstitucionCalendario
from infrastructure.models.courses import Cursos
from infrastructure.models.headquarters import Sedes
from infrastructure.models.typesCostMaterial import TiposCostoMaterial
from infrastructure.models.typesPrograms import TiposProgramas

TIPOS = (
    ('A', _('Años')),
    ('S', _('Semestres')),
    ('w', _('Semanas'))
)
class ProgramasSedes(Modelo):
    curso = models.ForeignKey(Cursos, on_delete=models.CASCADE)
    sede = models.ForeignKey(Sedes, on_delete=models.CASCADE)
    tipo_programa = models.ForeignKey(
        TiposProgramas, on_delete=models.PROTECT, null=True)
    duracion = models.IntegerField(
        blank=False, null=False, verbose_name=_('Duración'))
    tipo_duracion = models.CharField(
        max_length=1,
        choices=TIPOS,
        default='A',
        verbose_name=_('Tipo de Duración'))
    codigo = models.CharField(
        default='', max_length=30, verbose_name=_('Codigo de Programa'))
    calendario = models.ForeignKey(
        InstitucionCalendario,
        null=True,
        blank=True,
        on_delete=models.CASCADE)
    duracion_minima = models.CharField(
        max_length=50,
        null=False,
        blank=False,
        default='',
        verbose_name=_('Duracion Mínima'))
    nivel_entrada = models.CharField(
        max_length=50,
        null=False,
        blank=False,
        default='',
        verbose_name=_('Nivel de Entrada'))
    idioma = models.CharField(
        max_length=30,
        null=False,
        blank=False,
        default='',
        verbose_name=_('Idioma'))
    notas = models.TextField(null=True, blank=True, verbose_name=_('Notas'))
    requisitos = models.TextField(
        null=True, blank=True, default="", verbose_name=_('Requisitos'))
    precio_nacional = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name=_('Precio Nacional'))
    descuento_nac_porc = models.IntegerField(
        null=True,
        blank=True,
        default=0,
        verbose_name=_('Porcentaje de Descuento Nacional'))
    descuento_nac_fijo = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        default=0.0,
        verbose_name=_('Monto de Descuento Nacional'))
    precio_internacional = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name=_('Precio Internacional'))
    descuento_inter_porc = models.IntegerField(
        null=True,
        blank=True,
        default=0,
        verbose_name=_('Porcentaje de Descuento Internacional'))
    descuento_inter_fijo = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        default=0.0,
        verbose_name=_('Monto de Descuento Internacional'))
    tipo_precio = models.CharField(
        max_length=1,
        choices=TIPOS,
        default='A',
        verbose_name=_('Tipo de Precio'))
    costo_material_nacional = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name=_('Costo Material Nacional'))
    costo_material_internacional = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name=_('Costo Material Internacional'))
    tipo_costo_material_internacional = models.ForeignKey(
        TiposCostoMaterial, null=True, blank=True, on_delete=models.PROTECT)

    class Meta:
        db_table = 'programas_sedes'
        verbose_name = _('Programa Sede')
        verbose_name_plural = _('Programas Sedes')
        get_latest_by = 'id'
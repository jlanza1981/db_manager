from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.citys import Ciudades
from infrastructure.models.countries import Paises
from infrastructure.models.findOut import Enterarse


class InformacionCursoSede(Modelo):
    nombre = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Nombre'))
    apellido = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Apellido'))
    promo_code = models.CharField(
        max_length=50, null=True, blank=True, default="", verbose_name=_('Promo Code'))
    telefono = models.CharField(
        max_length=20,
        null=False,
        blank=False,
        verbose_name=_('Numero de Teléfono'))
    email = models.EmailField(
        max_length=80,
        null=False,
        blank=False,
        db_index=True,
        verbose_name=_('Correo Electronico'))
    pais = models.ForeignKey(
        Paises, null=False, blank=False, on_delete=models.PROTECT)
    ciudad = models.ForeignKey(Ciudades, on_delete=models.PROTECT)
    nivel = models.CharField(
        max_length=20,
        null=False,
        blank=False,
        verbose_name=_('Nivel de Ingles'))
    duracion = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        verbose_name=_('Duración Aproximada'))
    descripcion = models.TextField(
        null=True, blank=True, verbose_name=_('Descripción'))
    fecha_inicio_programa = models.DateField(
        null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    enterarse = models.ForeignKey(
        Enterarse, null=True, blank=True, on_delete=models.PROTECT)
    respondido = models.BooleanField(
        blank=True, default=False, verbose_name=_('Respondido'))

    def __str__(self):
        return self.ciudad

    class Meta:
        db_table = 'informacion_curso_sede'
        verbose_name = _('Información de Cursos y Sedes')
        verbose_name_plural = _('Informaciones de Cursos y Sedes')
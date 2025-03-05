from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.calendarOfInstitution import InstitucionCalendario
from infrastructure.models.coursesHeadquarters import CursosSedes
from infrastructure.models.intensity import Intensidad
from infrastructure.models.scheduleOfInstitution import InstitucionHorario
from infrastructure.models.typesCostMaterial import TiposCostoMaterial


class CursosSedesIntensidad(Modelo):
    curso_sede = models.ForeignKey(CursosSedes, on_delete=models.PROTECT)
    intensidad = models.ForeignKey(
        Intensidad, null=True, blank=True, default=None,on_delete=models.PROTECT)
    duracion = models.IntegerField(
        blank=True, null=True, default=0, verbose_name=_('Duración'))
    calendario = models.ForeignKey(
        InstitucionCalendario,
        null=True,
        blank=True,
        on_delete=models.PROTECT)
    horario = models.ForeignKey(
        InstitucionHorario, null=True, blank=True, on_delete=models.PROTECT)
    lecciones_semana = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        default=0.0,
        verbose_name=_('Lecciones por semana'))
    hora_semana = models.CharField(
        default=0, max_length=30, verbose_name=_('Horas de clase semanal'))
    costo_material = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name=_('Costo Material'))
    tipo_costo_material = models.ForeignKey(
        TiposCostoMaterial, null=True, blank=True, on_delete=models.PROTECT)

    class Meta:
        db_table = 'cursos_sedes_intensidad'
        verbose_name = _('Curso por Sede e Intensidad')
        verbose_name_plural = _('Cursos por Sedes e Intensidades')
        get_latest_by = 'id'
from django.db import models
from django.utils.translation import gettext_lazy as _

from core.models import BaseModel
from share.choices.reports import FORMAT_CHOICES

class ReportFilter(BaseModel):
    nombre = models.CharField(max_length=50, blank=True, null=True)
    tipo = models.CharField(max_length=50, blank=True, null=True)
    multiple = models.BooleanField(default=False)
    autocompletar = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'filtros'
        verbose_name = _('Filtro del reporte')
        verbose_name_plural = _('Filtros del reporte')

class ReportGroupInX(BaseModel):
    nombre = models.CharField(max_length=50, blank=True, null=True)
    tipo = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'tabla_definicion_agrupar'
        verbose_name = _('Agrupar reporte en X')
        verbose_name_plural = _('Agrupar reportes en X')

class ReportType(BaseModel):
    nombre = models.CharField(max_length=50, blank=True, null=True)
    tabla = models.CharField(max_length=50, blank=True, null=True)
    codigo_reporte = models.CharField(max_length=100, blank=True, null=True)
    formato_reporte = models.CharField(max_length=50, choices=FORMAT_CHOICES, blank=True, null=True)
    agrupar = models.ManyToManyField('reports.ReportGroupInX', through='reports.ReportTypeGroupAssociation')
    filtros = models.ManyToManyField('reports.ReportFilter', through='reports.ReportTypeFilterAssociation')

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'tablas_reportes'
        verbose_name = _('Tipo de Reporte')
        verbose_name_plural = _('Tipos de Reporte')

class ReportTypeGroupAssociation(BaseModel):
    agrupar = models.ForeignKey('reports.ReportGroupInX', on_delete=models.PROTECT)
    tipo_reporte = models.ForeignKey('reports.ReportType', on_delete=models.PROTECT)

    class Meta:
        db_table = 'tabla_reportes_agrupar_xtabla'
        verbose_name = _('Asociación Grupo/Reporte')
        verbose_name_plural = _('Asociaciones Grupo/Reporte')

class ReportTypeFilterAssociation(BaseModel):
    filtro = models.ForeignKey('reports.ReportFilter', on_delete=models.PROTECT)
    tipo_reporte = models.ForeignKey('reports.ReportType', on_delete=models.PROTECT)

    class Meta:
        db_table = 'tabla_reportes_filtros'
        verbose_name = _('Asociación Filtro/Reporte')
        verbose_name_plural = _('Asociaciones Filtro/Reporte')

class ReportField(BaseModel):
    tabla = models.ForeignKey('reports.ReportType', on_delete=models.CASCADE)
    nombre = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        db_table = 'tablas_reportes_campos'
        verbose_name = _('Campo del Reporte')
        verbose_name_plural = _('Campos de los Reporte')

class ReportFilterOption(BaseModel):
    filtro = models.ForeignKey('reports.ReportFilter', null=True, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=50, blank=True, null=True)
    tipo = models.CharField(max_length=50, blank=True, null=True)
    multiple = models.BooleanField(default=False)
    autocompletar = models.BooleanField(default=False)

    class Meta:
        db_table = 'filtros_opciones'
        verbose_name = _('Opción de Filtro')
        verbose_name_plural = _('Opciones de Filtros')

class Variable(BaseModel):
    name = models.CharField(max_length=255)
    codename = models.CharField(max_length=100)

    class Meta:
        db_table = 'variables'
        verbose_name = _('Variable')
        verbose_name_plural = _('Variables')
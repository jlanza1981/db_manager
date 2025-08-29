from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import BaseModel

class AcademicLevel(BaseModel):
    nombre = models.CharField(max_length=100)
    value_anterior = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'niveles_academicos'
        verbose_name = _('Novel Académico')
        verbose_name_plural = _('Niveles Académicos')

class Occupation(BaseModel):
    nombre = models.CharField(max_length=100)
    value_anterior = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'ocupaciones'
        verbose_name = _('Ocupacion')
        verbose_name_plural = _('Ocupaciones')

class TypesCredentials(BaseModel):
    nombre = models.CharField(max_length=100, verbose_name=_('Nombre de la Credencial'))

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'tipos_credenciales'
        verbose_name = _('Tipo de Credencial')
        verbose_name_plural = _('Tipos de Credenciales')
        get_latest_by = 'id'

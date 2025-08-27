from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import BaseModel
from profiles.models import UserAcademicInfo as ProfilesUserAcademicInfo, UserOccupation as ProfilesUserOccupation

# Canonical English models (using existing legacy tables) managed=False to avoid migration conflicts.
class AcademicLevel(BaseModel):
    nombre = models.CharField(max_length=100)
    value_anterior = models.CharField(max_length=100)
    class Meta:
        db_table = 'niveles_academicos'
        managed = False
        verbose_name = _('Academic Level')
        verbose_name_plural = _('Academic Levels')
    def __str__(self):
        return self.nombre

class Occupation(BaseModel):
    nombre = models.CharField(max_length=100)
    value_anterior = models.CharField(max_length=100)
    class Meta:
        db_table = 'ocupaciones'
        managed = False
        verbose_name = _('Occupation')
        verbose_name_plural = _('Occupations')
    def __str__(self):
        return self.nombre

class TypesCredentials(BaseModel):
    nombre = models.CharField(
        max_length=100,
        null=False,
        blank=False,
        verbose_name=_('Nombre de la Credencial'))

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'tipos_credenciales'
        get_latest_by = 'id'
# Proxies ahora apuntan a profiles.* para mantener compatibilidad legacy
class UserAcademicInfo(ProfilesUserAcademicInfo):
    class Meta:
        proxy = True
        verbose_name = _('User Academic Info (legacy)')
        verbose_name_plural = _('Users Academic Info (legacy)')

class UserOccupation(ProfilesUserOccupation):
    class Meta:
        proxy = True
        verbose_name = _('User Occupation (legacy)')
        verbose_name_plural = _('User Occupations (legacy)')

# Legacy Spanish proxies
class NivelesAcademicos(AcademicLevel):
    class Meta:
        proxy = True
        verbose_name = _('Nivel Académico (legacy)')
        verbose_name_plural = _('Niveles Académicos (legacy)')
class Ocupaciones(Occupation):
    class Meta:
        proxy = True
        verbose_name = _('Ocupación (legacy)')
        verbose_name_plural = _('Ocupaciones (legacy)')
class UsuarioNivelAcademico(UserAcademicInfo):
    class Meta:
        proxy = True
        verbose_name = _('Usuario Nivel Académico (legacy)')
        verbose_name_plural = _('Usuarios Niveles Académicos (legacy)')
class UsuarioOcupacion(UserOccupation):
    class Meta:
        proxy = True
        verbose_name = _('Usuario Ocupación (legacy)')
        verbose_name_plural = _('Usuarios Ocupación (legacy)')

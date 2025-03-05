from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.academicLevels import NivelesAcademicos
from infrastructure.models.countries import Paises
from infrastructure.models.users import Usuarios
from infrastructure.models.baseModel import Modelo

class UsuarioNivelAcademico(Modelo):
    NIVELES_ACADEMICOS = (('', _('Seleccione')),(_('SECUNDARIA'), _('BACHILLERATO / PREPARATORIA')),
                          (_('UNIVERSITARIO'), _('LICENCIATURA')),
                          (_('POSTGRADO'), _('POSTGRADO / MAESTRÍA'))
                         )

    NIVELES_INGLES = ((_('C1-C2'), _('Avanzado')),
                      (_('B2'), _('Intermedio / Avanzado')),
                      (_('B1'), _('Intermedio')),
                      (_('A2'), _('Principiante / Intermedio')),
                      (_('A1'), _('Principiante')))

    ESTATUS_NIVEL_ACADEMICO = (('', _('Seleccione')),('Graduado', _('GRADUADO')), ('Estudiando', _('ESTUDIANDO')), ('Otro', _('OTRO')))

    nivel_academico = models.CharField(
        max_length=80,
        null=True,
        blank=True,
        choices=NIVELES_ACADEMICOS,
        verbose_name=_('Nivel académico'))
    estatus_nivel_academico = models.CharField(
        max_length=20,
        default="",
        null=True,
        blank=True,
        choices=ESTATUS_NIVEL_ACADEMICO,
        verbose_name=_('Estatus del Nivel académico'))
    titulo = models.CharField(
        max_length=80,
        null=True,
        blank=True,
        verbose_name=_('Título obtenido'))
    nivel_ingles = models.CharField(
        max_length=5,
        default="",
        null=True,
        blank=True,
        choices=NIVELES_INGLES,
        verbose_name=_('Nivel de ingles'))
    estudio_extranjero = models.BooleanField(
        default=False, verbose_name=_('¿Ha estudiado en el extranjero?'))
    donde_estudio_extranjero = models.ManyToManyField(
        Paises,
        verbose_name=_('¿En donde estudio en el extranjero?'),
        blank=True)
    donde_texto = models.CharField(
        max_length=100,
        default="",
        null=True,
        blank=True,
        verbose_name=_('¿En donde estudio en el extranjero?'))
    usuario = models.ForeignKey(Usuarios,null=True, blank=True,default=0, on_delete=models.CASCADE)
    id_nivel_academico = models.ForeignKey(NivelesAcademicos, null=True, blank=True, on_delete=models.SET_NULL)

    class Meta:
        db_table = 'usuario_academico'
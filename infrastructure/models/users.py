from datetime import timezone
from django.utils.timezone import now
from django.contrib.auth.base_user import AbstractBaseUser
from django.contrib.auth.models import PermissionsMixin
from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.citys import Ciudades
from infrastructure.models.countries import Paises
from infrastructure.models.findOut import Enterarse

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.influencer import Influencer
from infrastructure.models.offices import Oficinas
from infrastructure.models.typeAdvisors import TipoAsesores
from infrastructure.models.typesUser import TiposUsuarios
from infrastructure.helpers.userManager import UsuariosManager

USERNAME_FIELD = 'email'

GENERO_CHOICES = (
    ('', _('Seleccione')),
    ('m', _('Hombre')),
    ('f', _('Mujer')),
)
TIPO_USUARIO = (
    ('LC', 'LC'),
    ('E', _('Estudiante')),
    ('I', _('Institucion educativa')),
    ('A', _('Arrendatarios')),
    ('S', _('Asesores')),
    ('F', _('Afiliados')),
    ('CR', 'CRM'),
)

GERENTES = (
    ('', _('Ninguno')),
    ('O', _('Gerente de Oficina')),
    ('R', _('Gerente Regional')),
    ('G', _('Gerente General')),
    ('P', _('Presidente')),
    ('A', _('Administrador')),
)

ESTADO_CIVIL_CHOICES = (
    ('', _('Seleccione')),
    ('CASADO', _('CASADO')),
    ('CONCUBINATO', _('CONCUBINATO')),
    ('DIVORCIADO', _('DIVORCIADO')),
    ('SEPARADO', _('SEPARADO')),
    ('SOLTERO', _('SOLTERO')),
    ('VIUDO', _('VIUDO'))
)
VISA_CHOICES = (
    ('', _('Seleccione')),
    ('si', _('SI')),
    ('no', _('NO'))
)
INFLUENCER = (
    ('EMP', _('EmpaqueLC')),
)
class Usuarios(AbstractBaseUser, PermissionsMixin):

    def rename_foto(self, filename):
        return path_and_rename("usuarios", filename)

    nombre = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Nombre'))
    apellido = models.CharField(
        max_length=100, null=True, blank=True, verbose_name=_('Apellido'))
    email = models.EmailField(
        max_length=80,
        null=False,
        blank=False,
        db_index=True,
        unique=True,
        verbose_name=_('Correo Electronico'))

    # documento nacional de identidad
    dni = models.CharField(
        max_length=25,
        null=True,
        blank=True,
        db_index=True,
        unique=True,
        verbose_name=_('Documento de Identidad'))
    cod_cliente_web = models.CharField(
        max_length=12,
        null=True,
        blank=True,
        db_index=True,
        verbose_name=_('Codigo de Usuario Estudiante'))
    pasaporte = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        unique=True,
        verbose_name=_('Numero de Pasaporte'))
    genero = models.CharField(
        choices=GENERO_CHOICES,
        max_length=15,
        null=True,
        blank=True,
        verbose_name=_('Sexo'))
    nacimiento = models.DateField(
        null=True, blank=True, verbose_name=_('Fecha de Nacimiento'))
    direccion = models.TextField(
        max_length=250, null=True, blank=True, verbose_name=_('Dirección Actual'))
    telefono = models.CharField(
        max_length=20, null=True, blank=True, verbose_name=_('Teléfono'))
    telefono_movil = models.CharField(
        max_length=20, null=True, blank=True, verbose_name=_('Teléfono Movil'))
    foto = models.FileField(
        max_length=200,
        null=True,
        blank=True,
        upload_to=rename_foto,
        verbose_name=_('Imagen'))
    foto_google = models.TextField(
        max_length=250,
        null=True,
        blank=True,
        verbose_name=_('Foto de Perfil de Google'))
    imagen_comprobante_idioma = models.FileField(
        max_length=200,
        null=True,
        blank=True,
        upload_to=rename_foto,
        verbose_name=_('Constancia de Idioma'))
    imagen_pasaporte = models.FileField(
        max_length=200,
        null=True,
        blank=True,
        upload_to=rename_foto,
        verbose_name=_('Pasaporte Digitalizado'))
    pais = models.ForeignKey(
        Paises,
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name='pais_residencia',
        verbose_name=_('País de Residencia'))
    pais_origen = models.ForeignKey(
        Paises,
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name='pais_origen',
        verbose_name=_('Nacionalidad'))
    ciudad = models.ForeignKey(
        Ciudades,
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        verbose_name=_('Ciudad de Residencia'))
    ciudad_origen = models.ForeignKey(
        Ciudades,
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name="ciudad_origen",
        verbose_name=_('Ciudad de Nacionalidad'))
    otra_nacionalidad = models.BooleanField(
        default=False, verbose_name=_('¿Tiene otra nacionalidad?'))
    cual_nacionalidad = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        verbose_name=_('¿Cual Nacionalidad?'))
    beca = models.BooleanField(default=False, verbose_name=_('¿Cuenta con una beca aprobada?'))
    proveerdor_beca = models.CharField(max_length=300, null=True, blank=True, default="", verbose_name=_('Nombre del Proveedor'))
    estado_civil = models.CharField(
        max_length=80,
        null=True,
        blank=True,
        default="",
        choices=ESTADO_CIVIL_CHOICES,
        verbose_name=_('Estado Civil'))
    tipo_usuario = models.CharField(max_length=2, default='LC')
    tipos_usuario = models.ManyToManyField(TiposUsuarios, verbose_name=_('Tipos de Usuario'))
    activo = models.BooleanField(_('Activo'), default=False)
    token = models.CharField(
        max_length=100, null=True, blank=True, verbose_name=_('Token'))
    origen = models.CharField(max_length=50, default='Normal')
    seccion_pagina = models.CharField(max_length=50, default='')
    promocode = models.CharField(
        max_length=15, null=True, blank=True,default='', verbose_name=_('Codigo de Promo'))
    referido = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name='asesor_referido',
        verbose_name=_('Asesor que lo atiende'))
    is_jefe_oficina = models.BooleanField(
        _('es jefe de oficina'),
        default=False,
        help_text=_('Se usa para saber si el usuario es jefe de la oficina a la que pertenece'),
    )
    gerente = models.CharField(choices=GERENTES, max_length=1, default='')
    oficina = models.ForeignKey(Oficinas, related_name='usuarios_oficina', null=True, on_delete=models.SET_NULL)
    cargo = models.CharField(max_length=50, default='', null=True, blank=True, verbose_name=_('Cargo de Usuario CRM'))
    enterarse = models.ForeignKey(Enterarse, on_delete=models.PROTECT, null=True, verbose_name=_('¿Cómo te enteraste de LC'))
    pagar_matricula = models.BooleanField(
        verbose_name=_('Pagar Matricula'),
        default=False,
        help_text=_('Permite al usuario asesor pagar las matriculas de clientes por la web')
        )
    tipo_asesor = models.ManyToManyField(
        TipoAsesores,
        verbose_name=_('¿Tipo de Asesor?'))
    meta = models.PositiveIntegerField(
        null=True, blank=True, default=0, verbose_name=_('Meta del Asesor'))
    sesion_blackfriday = models.BooleanField(_('Blackfriday'), default=False)
    sesion_live_canada = models.BooleanField(_('Live Canada Virtual'), default=False)
    visa = models.CharField(max_length=2,null=True, blank=True,default="",choices=VISA_CHOICES,verbose_name=_(' ¿Cuentas con visa vigente? '))
    pais_visa = models.CharField(max_length=100, null=True, blank=True, default="", verbose_name=_(' ¿De que país es su visa? '))
    influencer = models.ForeignKey(Influencer, on_delete=models.PROTECT, null=True, blank=True, verbose_name=_('Nombre del Influencer'))
    is_influencer = models.BooleanField(default=False, help_text='Influencer Marketing')

    is_active = models.BooleanField(
        _('active'),
        default=True,
        help_text=_(
            'Designates whether this user should be treated as active. '
            'Unselect this instead of deleting accounts.'),
    )
    is_staff = models.BooleanField(
        _('staff status'),
        default=False,
        help_text=_(
            'Designates whether the user can log into this admin site.'),
    )
    is_asistente = models.BooleanField(default=False, help_text='Asistente del Gerente de oficina')
    date_joined = models.DateTimeField(_('date joined'), default=now)
    recibe_noticias = models.BooleanField(
        default=False, verbose_name=_('Suscripción LC notícias'))
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='usuarios_set',
        blank=True,
        help_text=_(
            'The groups this user belongs to. A user will get all permissions granted to each of their groups.'),
        verbose_name=_('groups')
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='usuarios_set',
        blank=True,
        help_text=_('Specific permissions for this user.'),
        verbose_name=_('user permissions')
    )
    objects = UsuariosManager()

    def __str__(self):
        return str(self.nombre) + ' ' + str(self.apellido)

    class Meta:
        db_table = 'usuarios'
        verbose_name = _('Usuario')
        verbose_name_plural = _('Usuarios')
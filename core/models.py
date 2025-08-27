from django.db import models
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.contrib.auth.models import PermissionsMixin
from django.conf import settings
from  share.choicesCore import VISA_CHOICES, MANAGERS
from share.choices import GENDER_CHOICES, MARITAL_STATUS_CHOICES, SYSTEM_TYPES_CHOICES
from share.pathAndRename import path_and_rename
from django.contrib.auth.models import Group

def user_upload_to(instance, filename):
    return path_and_rename('usuarios', filename)
def advisor_upload_to(instance, filename):
    return path_and_rename('asesores', filename)

class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
        get_latest_by = 'created_at'
        ordering = ('-created_at', '-updated_at')
        default_permissions = ('add', 'change', 'delete', 'view')

class UserType(BaseModel):
    id = models.CharField(max_length=3, primary_key=True)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'tipos_usuarios'
        managed = False  # transicional
        verbose_name = _('Tipo de Usuario')
        verbose_name_plural = _('Tipos de Usuario')

class System(BaseModel):
    name = models.CharField(max_length=20, verbose_name=_('Nombre del Sistema'))
    type = models.CharField(choices=SYSTEM_TYPES_CHOICES, default='LC', max_length=3, null=False, verbose_name=_('Tipo de Sistema'))
    user_types = models.ManyToManyField(UserType)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'sistema'
        verbose_name = _('Sistema')
        verbose_name_plural = _('Sistemas')
        get_latest_by = 'id'
        ordering = ('id',)

class UserManager(BaseUserManager):
    use_in_migrations = False

    def _create_user(self, email, password, **extra_fields):
        if not email:
            raise ValueError('Email requerido')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_user(self, email=None, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)
        return self._create_user(email, password, **extra_fields)

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')

        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self._create_user(email, password, **extra_fields)

class SoftDeletionManager(models.Manager):
    def __init__(self, *args, **kwargs):
        self.alive_only = kwargs.pop('alive_only', True)
        super(SoftDeletionManager, self).__init__(*args, **kwargs)

    def get_queryset(self):
        if self.alive_only:
            return SoftDeletionQuerySet(self.model, using=self._db).filter(activo=True)
        return SoftDeletionQuerySet(self.model, using=self._db).filter(activo=False)

    def hard_delete(self):
        return self.get_queryset().hard_delete()

class SoftDeletionQuerySet(models.QuerySet):
    def delete(self):
        # Marca como inactivo (soft delete)
        return super(SoftDeletionQuerySet, self).update(activo=False)

    def hard_delete(self):
        return super(SoftDeletionQuerySet, self).delete()

    def alive(self):
        return self.filter(activo=False)

    def dead(self):
        return self.exclude(activo=False)

class SoftDeletionModel(BaseModel):
    activo = models.BooleanField(default=True, verbose_name=_('Activo'))
    objects = SoftDeletionManager()
    all_objects = SoftDeletionManager(alive_only=False)
    class Meta:
        abstract = True
    def delete(self, using=None, keep_parents=False):
        self.activo = False
        self.save(update_fields=['activo'])
    def hard_delete(self, using=None, keep_parents=False):
        super().delete(using=using, keep_parents=keep_parents)

class TypeAdvisor(BaseModel):
    tipo = models.CharField(max_length=100)

    class Meta:
        db_table = 'tipo_asesores'

class User(AbstractBaseUser, PermissionsMixin):

    nombre = models.CharField(max_length=100, verbose_name=_('Nombre'))
    apellido = models.CharField(max_length=100, null=True, blank=True, verbose_name=_('Apellido'))
    email = models.EmailField(max_length=80, unique=True, db_index=True, verbose_name=_('Correo Electronico'))
    dni = models.CharField(max_length=25, null=True, blank=True, db_index=True, unique=True, verbose_name=_('Documento de Identidad'))
    cod_cliente_web = models.CharField(max_length=12, null=True, blank=True, db_index=True, verbose_name=_('Codigo de Usuario Estudiante'))
    pasaporte = models.CharField(max_length=20, null=True, blank=True, unique=True, verbose_name=_('Numero de Pasaporte'))
    genero = models.CharField(choices=GENDER_CHOICES, max_length=15, null=True, blank=True, verbose_name=_('Sexo'))
    nacimiento = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Nacimiento'))
    direccion = models.TextField(max_length=250, null=True, blank=True, verbose_name=_('Dirección Actual'))
    telefono = models.CharField(max_length=20, null=True, blank=True, verbose_name=_('Teléfono'))
    telefono_movil = models.CharField(max_length=20, null=True, blank=True, verbose_name=_('Teléfono Movil'))
    foto = models.FileField(max_length=200, null=True, blank=True, upload_to=user_upload_to, verbose_name=_('Imagen'))
    foto_google = models.TextField(max_length=250, null=True, blank=True, verbose_name=_('Foto de Perfil de Google'))
    imagen_comprobante_idioma = models.FileField(max_length=200, null=True, blank=True, upload_to=user_upload_to, verbose_name=_('Constancia de Idioma'))
    imagen_pasaporte = models.FileField(max_length=200, null=True, blank=True, upload_to=user_upload_to, verbose_name=_('Pasaporte Digitalizado'))
    pais = models.ForeignKey('geography.Country', null=True, blank=True, on_delete=models.PROTECT, related_name='pais_residencia', verbose_name=_('País de Residencia'))
    pais_origen = models.ForeignKey('geography.Country', null=True, blank=True, on_delete=models.PROTECT, related_name='pais_origen', verbose_name=_('Nacionalidad'))
    ciudad = models.ForeignKey('geography.City', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Ciudad de Residencia'))
    ciudad_origen = models.ForeignKey('geography.City', null=True, blank=True, on_delete=models.PROTECT, related_name='ciudad_origen', verbose_name=_('Ciudad de Nacionalidad'))
    otra_nacionalidad = models.BooleanField(default=False, verbose_name=_('¿Tiene otra nacionalidad?'))
    cual_nacionalidad = models.CharField(max_length=50, null=True, blank=True, verbose_name=_('¿Cual Nacionalidad?'))
    beca = models.BooleanField(default=False, verbose_name=_('¿Cuenta con una beca aprobada?'))
    proveerdor_beca = models.CharField(max_length=300, null=True, blank=True, default='', verbose_name=_('Nombre del Proveedor'))
    estado_civil = models.CharField(max_length=80, null=True, blank=True, default='', choices=MARITAL_STATUS_CHOICES, verbose_name=_('Estado Civil'))
    tipo_usuario = models.CharField(max_length=2, default='LC')
    tipos_usuario = models.ManyToManyField(UserType, verbose_name=_('Tipos de Usuario'))
    activo = models.BooleanField(_('Activo'), default=False)
    token = models.CharField(max_length=100, null=True, blank=True, verbose_name=_('Token'))
    origen = models.CharField(max_length=50, default='Website')
    seccion_pagina = models.CharField(max_length=50, default='')
    promocode = models.CharField(max_length=15, null=True, blank=True, default='', verbose_name=_('Codigo de Promo'))
    referido = models.ForeignKey('self', null=True, blank=True, on_delete=models.PROTECT, related_name='asesor_referido', verbose_name=_('Asesor que lo atiende'))
    is_jefe_oficina = models.BooleanField(_('es jefe de oficina'), default=False, help_text=_('Se usa para saber si el usuario es jefe de la oficina a la que pertenece'))
    gerente = models.CharField(choices=MANAGERS, max_length=1, default='')
    oficina = models.ForeignKey('website.Offices', related_name='usuarios_oficina', null=True, on_delete=models.SET_NULL)
    cargo = models.CharField(max_length=50, default='', null=True, blank=True, verbose_name=_('Cargo de Usuario CRM'))
    enterarse = models.ForeignKey('marketing.FindOut', on_delete=models.PROTECT, null=True, verbose_name=_('¿Cómo te enteraste de LC'))
    pagar_matricula = models.BooleanField(verbose_name=_('Pagar Matricula'), default=False, help_text=_('Permite al usuario asesor pagar las matriculas de clientes por la web'))
    tipo_asesor = models.ManyToManyField('core.TypeAdvisor', verbose_name=_('¿Tipo de Asesor?'))
    meta = models.PositiveIntegerField(null=True, blank=True, default=0, verbose_name=_('Meta del Asesor'))
    sesion_blackfriday = models.BooleanField(_('Blackfriday'), default=False)
    sesion_live_canada = models.BooleanField(_('Live Canada Virtual'), default=False)
    visa = models.CharField(max_length=2, null=True, blank=True, default='', choices=VISA_CHOICES, verbose_name=_(' ¿Cuentas con visa vigente? '))
    pais_visa = models.CharField(max_length=100, null=True, blank=True, default='', verbose_name=_(' ¿De que país es su visa? '))
    influencer = models.ForeignKey('marketing.Influencer', on_delete=models.PROTECT, null=True, blank=True, verbose_name=_('Nombre del Influencer'))
    is_influencer = models.BooleanField(default=False, help_text='Influencer Marketing')
    is_active = models.BooleanField(_('active'), default=True, help_text=_('Designates whether this user should be treated as active. Unselect this instead of deleting accounts.'))
    is_staff = models.BooleanField(_('staff status'), default=False, help_text=_('Designates whether the user can log into this admin site.'))
    is_asistente = models.BooleanField(default=False, help_text='Asistente del Gerente de oficina')
    date_joined = models.DateTimeField(_('date joined'), auto_now_add=True)
    recibe_noticias = models.BooleanField(default=False, verbose_name=_('Suscripción LC notícias'))
    groups = models.ManyToManyField('auth.Group', related_name='usuarios_set', blank=True, verbose_name=_('groups'))
    user_permissions = models.ManyToManyField('auth.Permission', related_name='usuarios_set', blank=True, verbose_name=_('user permissions'))

    objects = UserManager()

    def __str__(self):
        return f"{self.nombre} {self.apellido or ''}".strip()

    class Meta:
        db_table = 'usuarios'
        verbose_name = _('Usuario')
        verbose_name_plural = _('Usuarios')

def get_anonymous_guardian_user_instance(user):
    user, _ = User.objects.get_or_create(email='anonymoususer')
    return user
# Tokens (mantienen misma tabla que legacy). Se marcan transicionales.
class Token(models.Model):
    key = models.CharField(_('Key'), max_length=40, primary_key=True)
    user = models.OneToOneField(settings.AUTH_USER_MODEL if hasattr(settings, 'AUTH_USER_MODEL') else 'auth.User', related_name='auth_token', on_delete=models.CASCADE, verbose_name=_('User'))
    created = models.DateTimeField(_('Created'), auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.key:
            import binascii, os
            self.key = binascii.hexlify(os.urandom(20)).decode()
        return super().save(*args, **kwargs)

    def __str__(self):
        return self.key

    class Meta:
        db_table = 'authtoken_token'
        managed = False  # transicional
        verbose_name = _('Authtoken')
        verbose_name_plural = _('Authtokens')

class UserToken(models.Model):
    key = models.CharField(verbose_name=_('Key'), max_length=40, primary_key=True)
    usuario = models.OneToOneField(settings.AUTH_USER_MODEL if hasattr(settings, 'AUTH_USER_MODEL') else 'auth.User', related_name='auth_token_afiliados', on_delete=models.CASCADE, verbose_name=_('Usuario'))
    expired = models.DateTimeField(verbose_name=_('Expired'), null=False)
    created = models.DateTimeField(verbose_name=_('Created'), auto_now_add=True)

    class Meta:
        db_table = 'usuarios_token'
        managed = False  # transicional
        verbose_name = _('Token')
        verbose_name_plural = _('Tokens')

class GroupProfile(BaseModel):
    group = models.OneToOneField(Group, unique=True, on_delete=models.CASCADE)
    sistema = models.ForeignKey('core.System', null=True, on_delete=models.CASCADE)

    def validate_unique(self, exclude=None):
        qs = GroupProfile.objects.filter(sistema=self.sistema)
        if self.pk is None and qs.filter(group__name__exact=self.group.name).exists():
            from django.core.exceptions import ValidationError
            raise ValidationError("item already exists")

    class Meta:
        db_table = 'auth_group_profiles'
        verbose_name = _('Perfil de Grupo')
        verbose_name_plural = _('Perfiles de Grupo')
        ordering = ('group',)

class Offices(BaseModel):
    nombre = models.CharField(max_length=100, null=False, blank=False, verbose_name=_('Nombre de la Oficina'))
    pais = models.ForeignKey('geography.Country', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Pais'))
    ciudad = models.ForeignKey('geography.City', on_delete=models.CASCADE, verbose_name=_('Ciudad'))
    email = models.EmailField(max_length=80, null=True, blank=True, db_index=True, unique=True, verbose_name=_('Correo Electronico'))
    socio = models.BooleanField(blank=True, default=False, verbose_name=_('Socio'))
    direccion = models.TextField(max_length=250, null=True, blank=True, verbose_name=_('Dirección'))
    iframe_ubicacion = models.URLField(max_length=300, null=False, blank=False, verbose_name=_('Link Google Maps Embed'))
    multimedia = models.ManyToManyField('media.Multimedia')
    logo = models.ForeignKey('media.Multimedia', null=True, related_name='oficinas_logo', verbose_name=_('logo'), on_delete=models.SET_NULL)

    def __str__(self):
        try:
            return self.nombre + ' / ' + self.ciudad.ciudad + ' / ' + self.pais.pais
        except Exception:
            return self.nombre

    class Meta:
        db_table = 'oficinas'
        verbose_name = _('Oficina')
        verbose_name_plural = _('Oficinas')
        unique_together = ('pais', 'ciudad', 'direccion')
        managed = False

class OfficeTelephones(BaseModel):
    oficina = models.ForeignKey('core.Offices', null=False, blank=False, on_delete=models.CASCADE)
    numero = models.CharField( max_length=20, null=False, blank=False, verbose_name=_('Numero'))

    def __str__(self):
        return self.numero

    class Meta:
        db_table = 'oficinas_telefonos'
        verbose_name = _('Telefono de oficina')
        verbose_name_plural = _('Telefonos de oficinas')

class Advisor(BaseModel):
    nombre = models.CharField(max_length=200, null=False, blank=False, verbose_name=_('Nombre'))
    apellido = models.CharField(max_length=200, null=False, blank=False, verbose_name=_('Apellido'))
    cedula = models.CharField(max_length=15, null=False, blank=False, db_index=True, unique=True,         verbose_name=_('Documento de Identidad'))
    edad = models.PositiveIntegerField(null=False, blank=False, default=0, verbose_name=_('Edad'))
    descripcion = models.TextField(null=False, blank=False, verbose_name=_('Descripción'))
    genero = models.CharField(choices=GENDER_CHOICES, max_length=15, null=False, blank=False, verbose_name=_('Genero'))
    telefono = models.CharField(max_length=20, null=False, blank=False, verbose_name=_('Teléfono'))
    correo = models.EmailField(max_length=80, null=False, blank=False, db_index=True, unique=True, verbose_name=_('Correo Electronico'))
    foto = models.FileField(max_length=200, null=False, blank=False, upload_to=advisor_upload_to, verbose_name=_('Foto'))
    fecha_nacimiento = models.DateField(auto_now_add=False, editable=True, null=False, blank=False, verbose_name=_('Fecha de Nacimiento'))
    activo = models.BooleanField(default=True, verbose_name=_('Activo'))
    pais = models.ForeignKey('geography.Country', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Pais de Asesoria'))

    def __str__(self):
        return self.nombre + " " + self.apellido

    class Meta:
        db_table = 'asesores'
        verbose_name = _('Asesor')
        verbose_name_plural = _('Asesores')

class PasswordRestore(BaseModel):
    usuario = models.OneToOneField('core.User', on_delete=models.CASCADE)
    codigo = models.CharField(max_length=130, null=False, blank=False)
    expired = models.BooleanField(verbose_name=_('Expiro codigo'), default=False)

    class Meta:
        db_table = 'usuarios_password_restore'
        verbose_name = _('Restaurar Contraseña')
        verbose_name_plural = _('Restaurar Contraseñas')
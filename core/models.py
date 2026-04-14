from datetime import date

from django.db import models
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.contrib.auth.models import PermissionsMixin
from django.apps import apps
from django.utils import timezone  # ensure timezone import

from share.choices.core import VISA_CHOICES, MANAGERS
from share.choices.choices import GENDER_CHOICES, MARITAL_STATUS_CHOICES, SYSTEM_TYPES_CHOICES
from share.path_and_rename import path_and_rename
from django.contrib.auth.models import Group
try:
    from django.db.models import JSONField
except ImportError:
    from django.contrib.postgres.fields import JSONField

def user_upload_to(instance, filename):
    return path_and_rename('usuarios', filename)


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('fecha de Emisión'))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_('fecha de Actualizacion'))

    class Meta:
        abstract = True
        get_latest_by = 'created_at'
        ordering = ('-created_at', '-updated_at')
        default_permissions = ('add', 'change', 'delete', 'view')

class UserType(BaseModel):
    id = models.CharField(max_length=3, primary_key=True)
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'tipos_usuarios'
        verbose_name = _('Tipo de Usuario')
        verbose_name_plural = _('Tipos de Usuario')

class System(BaseModel):
    nombre = models.CharField(max_length=20, verbose_name=_('Nombre del Sistema'))
    tipo = models.CharField(choices=SYSTEM_TYPES_CHOICES, default='ADM', max_length=3, null=False, verbose_name=_('Codigo del Sistema'))
    tipos_usuario = models.ManyToManyField(UserType)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'sistema'
        verbose_name = _('Sistema')
        verbose_name_plural = _('Sistemas')
        get_latest_by = 'id'
        ordering = ('id',)

# --- RESTORED ApiKeySystem MODEL ---
class ApiKeySystem(BaseModel):
    system = models.ForeignKey(System, on_delete=models.CASCADE, related_name='api_keys')
    name = models.CharField(max_length=50, null=True, blank=True, help_text='Optional key label')
    key_prefix = models.CharField(max_length=16, db_index=True)
    hashed_key = models.CharField(max_length=64, unique=True)
    is_active = models.BooleanField(default=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    last_used_at = models.DateTimeField(null=True, blank=True)
    revoked_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'system_api_keys'
        verbose_name = 'API Key System'
        verbose_name_plural = 'API Keys Systems'
        indexes = [
            models.Index(fields=['system', 'key_prefix']),
            models.Index(fields=['is_active']),
        ]
        constraints = [
            models.UniqueConstraint(fields=['system', 'key_prefix'], name='uniq_system_key_prefix')
        ]

    def __str__(self):
        return f"{self.system.nombre}::{self.key_prefix}"

    def mark_used(self):
        self.last_used_at = timezone.now()
        self.save(update_fields=['last_used_at'])

    def revoke(self):
        self.is_active = False
        self.revoked_at = timezone.now()
        self.save(update_fields=['is_active', 'revoked_at'])

# --- FIXED UserManager (removing corrupted fields) ---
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
        super().__init__(*args, **kwargs)

    def get_queryset(self):
        if self.alive_only:
            return SoftDeletionQuerySet(self.model, using=self._db).filter(activo=True)
        return SoftDeletionQuerySet(self.model, using=self._db).filter(activo=False)

    def hard_delete(self):
        return self.get_queryset().delete()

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

    def delete(self, using=None, keep_parents=False):
        self.activo = False
        self.save(update_fields=['activo'])

    def hard_delete(self, using=None, keep_parents=False):
        super().delete(using=using, keep_parents=keep_parents)

    class Meta:
        abstract = True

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
    pais = models.ForeignKey('geography.Countries', null=True, blank=True, on_delete=models.PROTECT, related_name='pais_residencia', verbose_name=_('País de Residencia'))
    pais_origen = models.ForeignKey('geography.Countries', null=True, blank=True, on_delete=models.PROTECT, related_name='pais_origen', verbose_name=_('Nacionalidad'))
    ciudad = models.ForeignKey('geography.Cities', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Ciudad de Residencia'))
    ciudad_origen = models.ForeignKey('geography.Cities', null=True, blank=True, on_delete=models.PROTECT, related_name='ciudad_origen', verbose_name=_('Ciudad de Nacionalidad'))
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
    oficina = models.ForeignKey('Offices', related_name='usuarios_oficina', null=True, on_delete=models.SET_NULL)
    cargo = models.CharField(max_length=50, default='', null=True, blank=True, verbose_name=_('Cargo de Usuario CRM'))
    enterarse = models.ForeignKey('marketing.FindOut', on_delete=models.PROTECT, null=True, verbose_name=_('¿Cómo te enteraste de LC'))
    pagar_matricula = models.BooleanField(verbose_name=_('Pagar Matricula'), default=False, help_text=_('Permite al usuario asesor pagar las matriculas de clientes por la web'))
    tipo_asesor = models.ManyToManyField('TypeAdvisor', verbose_name=_('¿Tipo de Asesor?'))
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
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['nombre', 'apellido']
    objects = UserManager()

    def __str__(self):
        return f"{self.nombre} {self.apellido or ''}".strip()

    def identity_document(self):
        return self.dni if self.dni else self.pasaporte

    def get_full_name(self):
        full_name = '%s %s' % (self.nombre, self.apellido)
        return full_name.strip()

    def get_email(self):
        return self.email.lower()

    def calculate_age(self):
        if not self.nacimiento:
            return 0
        hoy = date.today()
        return hoy.year - self.nacimiento.year - ((hoy.month, hoy.day) < (self.nacimiento.month, self.nacimiento.day))

    def generate_unique_student_code(self):
        cod = str(self.id)
        self.cod_cliente_web = "LC-{}".format('00000000'[len(cod):] + cod)

    def save(self, *args, **kwargs):
        self.email = self.email.lower()
        super().save(*args, **kwargs)  # Guarda para que self.id exista
        if not self.cod_cliente_web:
            self.generate_unique_student_code()
            super().save(update_fields=['cod_cliente_web'])

    class Meta:
        db_table = 'usuarios'
        verbose_name = _('Usuario')
        verbose_name_plural = _('Usuarios')
        permissions = [
            ("view_list_student", "Can view Estudiantes"),
        ]

def get_anonymous_guardian_user_instance(user):
    user, _ = User.objects.get_or_create(email='anonymoususer')
    return user

class GroupProfile(BaseModel):
    group = models.OneToOneField(Group, unique=True, on_delete=models.CASCADE)
    sistema = models.ForeignKey('System', null=True, on_delete=models.CASCADE)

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



class PasswordRestore(BaseModel):
    usuario = models.OneToOneField('User', on_delete=models.CASCADE)
    codigo = models.CharField(max_length=130, null=False, blank=False)
    expired = models.BooleanField(verbose_name=_('Expiro codigo'), default=False)

    class Meta:
        db_table = 'usuarios_password_restore'
        verbose_name = _('Restaurar Contraseña')
        verbose_name_plural = _('Restaurar Contraseñas')

class Offices(BaseModel):
    nombre = models.CharField(max_length=100, null=False, blank=False, verbose_name=_('Nombre de la Oficina'))
    pais = models.ForeignKey('geography.Countries', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Pais'))
    ciudad = models.ForeignKey('geography.Cities', on_delete=models.CASCADE, verbose_name=_('Ciudad'))
    email = models.EmailField(max_length=80, null=True, blank=True, db_index=True, unique=True, verbose_name=_('Correo Electronico'))
    socio = models.BooleanField(blank=True, default=False, verbose_name=_('Socio'))
    direccion = models.TextField(max_length=250, null=True, blank=True, verbose_name=_('Dirección'))
    iframe_ubicacion = models.URLField(max_length=300, null=False, blank=False, verbose_name=_('Link Google Maps Embed'))
    multimedia = models.ManyToManyField('media.Multimedia')
    logo = models.ForeignKey('media.Multimedia', null=True, related_name='oficinas_logo', verbose_name=_('logo'), on_delete=models.SET_NULL)

    def __str__(self):
        try:
            return f"{self.nombre} / {self.ciudad.ciudad} / {self.pais.pais}".strip()
        except Exception:
            return self.nombre

    class Meta:
        db_table = 'oficinas'
        verbose_name = _('Oficina')
        verbose_name_plural = _('Oficinas')
        unique_together = ('pais', 'ciudad', 'direccion')

class OfficeTelephones(BaseModel):
    oficina = models.ForeignKey('Offices', null=False, blank=False, on_delete=models.CASCADE, related_name='core_telefonos_oficina')
    numero = models.CharField( max_length=20, null=False, blank=False, verbose_name=_('Numero'))

    def __str__(self):
        return self.numero

    class Meta:
        db_table = 'oficinas_telefonos'
        verbose_name = _('Telefono de oficina')
        verbose_name_plural = _('Telefonos de oficinas')

class CountriesImages(BaseModel):
    pais = models.ForeignKey('geography.Countries', verbose_name=_('País'),on_delete=models.CASCADE)
    multimedia = models.ForeignKey('media.Multimedia', verbose_name=_('Imagen'),on_delete=models.CASCADE)

    def save(self, *args, **kwargs):
        id_pais = self.pais.id
        countries = apps.get_model('geography', 'Countries')
        data_pais = countries.objects.get(id=id_pais)
        self.url = slugify(data_pais.pais)
        super(CountriesImages, self).save(*args, **kwargs)

    def __str__(self):
        return self.pais.pais

    class Meta:
        db_table = 'paises_imagen'
        verbose_name = _('Imagen por país')
        verbose_name_plural = _('Imagenes por paises')
        unique_together = (
            ('pais'),
            ('multimedia'),
        )

class InboxEvent(BaseModel):
    provider = models.CharField(max_length=50)
    event_type = models.CharField(max_length=100)
    event_id = models.CharField(max_length=200, unique=True)
    payload = JSONField(null=False, blank=False)  # Compatible con migraciones desde LC (Django 2.2)
    processed = models.BooleanField(default=False)
    payer_name = models.CharField(max_length=200, null=True, blank=True, verbose_name=_('Nombre del Pagador'))
    payment_order_id= models.IntegerField(default=0, verbose_name=_('ID de la orden de pago'))

    def __str__(self):
        return self.event_type

    class Meta:
        db_table = 'inbox_event'
        verbose_name = _('Entrada de evento de pago')
        verbose_name_plural = _('Entradas de eventos de pago')
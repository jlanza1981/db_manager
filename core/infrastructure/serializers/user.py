from __future__ import annotations
from typing import Any
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.apps import apps
from rest_framework import serializers

User = get_user_model()


class PasswordGroupsMixin:
    password = serializers.CharField(write_only=True, required=False, allow_blank=False, allow_null=True)
    groups = serializers.PrimaryKeyRelatedField(queryset=Group.objects.all(), many=True, required=False)
    @staticmethod
    def create(validated_data: dict[str, Any]) -> User:  # type: ignore[override]
        groups = validated_data.pop('groups', None)
        password = validated_data.pop('password', None)
        user = User.objects.create_user(password=password, **validated_data)

        if groups is not None:
            user.groups.set(groups)

        user_type = validated_data.pop('user_type', None)
        if user_type is not None:
            user.tipos_usuario.set(user_type)
        return user

    @staticmethod
    def update(instance: User, validated_data: dict[str, Any]) -> User:  # type: ignore[override]
        password = validated_data.pop('password', None)
        for attr, val in validated_data.items():
            setattr(instance, attr, val)
        if password:
            instance.set_password(password)
        instance.save()


class UniqueEmailValidationMixin:
    def validate_email(self, value: str) -> str:
        if not value:
            return value
        email_norm = User.objects.normalize_email(value)
        qs = User.objects.filter(email=email_norm)
        instance = getattr(self, 'instance', None)
        if instance is not None:
            qs = qs.exclude(pk=instance.pk)
        if qs.exists():
            raise serializers.ValidationError('Ya existe un usuario con este email.')
        return email_norm

class UserSerializer(UniqueEmailValidationMixin, PasswordGroupsMixin, serializers.ModelSerializer):
    """Lectura pública de datos básicos del usuario."""

    class Meta:
        model = User
        fields = (
            'id', 'nombre', 'apellido', 'nacimiento', 'pais_origen', 'telefono_movil',
            'email', 'password', 'origen', 'groups', 'token', 'activo', 'is_active',
            'tipos_usuario',
        )
        read_only_fields = fields

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        user_type_model = apps.get_model('core', 'UserType')
        self.fields['tipos_usuario'] = serializers.PrimaryKeyRelatedField(
            queryset=user_type_model.objects.all(), many=True, required=False
        )

class UserStudentCreateSerializer(UserSerializer):
    class Meta(UserSerializer.Meta):
        fields = UserSerializer.Meta.fields + (
            'enterarse', 'recibe_noticias', 'promocode',
        )
        read_only_fields = fields

class UserStudentUpdateSerializer(UserStudentCreateSerializer):
    pass

class UserCRMCreateSerializer(UserSerializer):
    class Meta(UserSerializer.Meta):
        fields = UserSerializer.Meta.fields + (
            'is_jefe_oficina', 'gerente', 'pagar_matricula',
            'meta', 'genero', 'direccion', 'cargo', 'oficina',
            'is_asistente', 'is_influencer', 'influencer', 'foto',
            'dni', 'telefono',
        )
        read_only_fields = fields

class UserCRMUpdateSerializer(UserCRMCreateSerializer):
   pass

class UserCMSCreateSerializer(UserSerializer):
    fields = UserSerializer.Meta.fields + (
        'direccion', 'oficina', 'foto', 'telefono',
    )
    read_only_fields = fields

class UserCMSUpdateSerializer(UserCMSCreateSerializer):
    pass

class UserUpdateSerializer(UserSerializer):
    class Meta:
        model = User
        fields = UserSerializer.Meta.fields + (
            'genero', 'cual_nacionalidad', 'estado_civil',
            'enterarse', 'visa', 'pais_visa', 'beca', 'proveerdor_beca'
        )
        extra_kwargs = {'email': {'required': False}}
# Repositorio de acceso a datos para el modelo User del app core
from __future__ import annotations
from typing import Optional, Iterable, Any, Dict
from django.contrib.auth import get_user_model
from django.db import transaction
from django.core.exceptions import ObjectDoesNotExist
from core.domain.exceptions import UserNotFound
# Nota: Esta implementación cumple el protocolo IUserRepository definido en
# core.domain.interfaces.repositories.user_repository

User = get_user_model()


class UserRepository:
    """Repositorio para el modelo User.

    Provee operaciones de consulta y modificación aislando al resto de la capa
    de servicios del ORM de Django. Facilita el testeo y futuros cambios.
    """

    model = User

    # -------- Consultas --------
    def get_by_id(self, user_id: Any) -> User:
        try:
            return self.model.objects.get(pk=user_id)
        except ObjectDoesNotExist as exc:
            raise UserNotFound(f"Usuario id={user_id} no encontrado") from exc


    def get_by_email(self, email: str) -> User:
        email_norm = self.model.objects.normalize_email(email)
        try:
            return self.model.objects.get(email=email_norm)
        except ObjectDoesNotExist as exc:
            raise UserNotFound(f"Usuario email={email} no encontrado") from exc

    def try_get_by_email(self, email: str) -> Optional[User]:
        email_norm = self.model.objects.normalize_email(email)
        return self.model.objects.filter(email=email_norm).first()

    def list(self, *, activo: Optional[bool] = None, is_active: Optional[bool] = None) -> Iterable:
        qs = self.model.objects.all()
        if activo is not None:
            qs = qs.filter(activo=activo)
        if is_active is not None:
            qs = qs.filter(is_active=is_active)
        return qs

    # -------- Creación / actualización --------
    @transaction.atomic
    def create_user(self, *, email: str, password: Optional[str] = None, **extra_fields) -> User:
        # Se delega a create_user de UserManager para asegurar hashing
        user = self.model.objects.create_user(email=email, password=password, **extra_fields)
        return user

    @transaction.atomic
    def create_superuser(self, *, email: str, password: str, **extra_fields) -> User:
        return self.model.objects.create_superuser(email=email, password=password, **extra_fields)

    @transaction.atomic
    def update_user(self, user: User, **fields) -> User:
        for k, v in fields.items():
            setattr(user, k, v)
        user.save(update_fields=list(fields.keys()))
        return user

    @transaction.atomic
    def set_password(self, user: User, new_password: str, *, commit: bool = True) -> User:
        user.set_password(new_password)
        if commit:
            user.save(update_fields=["password"])
        return user

    @transaction.atomic
    def deactivate(self, user: User, *, commit: bool = True) -> User:
        # El modelo tiene dos banderas: activo (propietaria del negocio) e is_active (propia de Django)
        user.activo = False
        user.is_active = False
        if commit:
            user.save(update_fields=["activo", "is_active"])
        return user

    @transaction.atomic
    def activate(self, user: User, *, commit: bool = True) -> User:
        user.activo = True
        user.is_active = True
        if commit:
            user.save(update_fields=["activo", "is_active"])
        return user

    # -------- Utilidades --------
    def exists_email(self, email: str) -> bool:
        email_norm = self.model.objects.normalize_email(email)
        return self.model.objects.filter(email=email_norm).exists()

    def as_dict(self, user: User, *, include_sensitive: bool = False) -> Dict[str, Any]:
        data = {
            "id": user.pk,
            "nombre": user.nombre,
            "apellido": user.apellido,
            "email": user.email,
            "activo": user.activo,
            "is_active": user.is_active,
            "tipo_usuario": user.tipo_usuario,
            "date_joined": user.date_joined,
        }
        if include_sensitive:
            data.update({
                "dni": user.dni,
                "telefono": user.telefono,
                "telefono_movil": user.telefono_movil,
            })
        return data


__all__ = ["UserRepository"]

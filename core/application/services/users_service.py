from __future__ import annotations
from typing import Any, Dict, Optional
from django.contrib.auth.models import Group
from core.domain.interfaces.repositories.user_repository import IUserRepository
from core.domain.exceptions import UserNotFound


class UserService:
    """Aplicación: coordina repositorio y reglas simples para User."""

    def __init__(self, repo: IUserRepository):
        self.repo = repo

    # ---- Create por tipo ----
    def create_student(self, data: Dict[str, Any]):
        groups = data.pop('groups', None)
        password = data.pop('password', None)
        user = self.repo.create_user(password=password, **data)
        if groups is not None:
            user.groups.set(groups)
        return user

    def create_crm(self, data: Dict[str, Any]):
        tipos = data.pop('tipos_usuario', None)
        groups = data.pop('groups', None)
        password = data.pop('password', None)
        user = self.repo.create_user(password=password, **data)
        if groups is not None:
            user.groups.set(groups)
        if tipos is not None:
            user.tipos_usuario.set(tipos)
        return user

    def create_cms(self, data: Dict[str, Any]):
        groups = data.pop('groups', None)
        password = data.pop('password', None)
        user = self.repo.create_user(password=password, **data)
        if groups is not None:
            user.groups.set(groups)
        return user

    # ---- Update genérico (sirve para Student/CRM/CMS según campos) ----
    def update_user(self, user_id: Any, data: Dict[str, Any]):
        user = self.repo.get_by_id(user_id)
        password = data.pop('password', None)
        groups = data.pop('groups', None)
        tipos = data.pop('tipos_usuario', None) if 'tipos_usuario' in data else None
        # Resto de campos directos
        if data:
            user = self.repo.update_user(user, **data)
        if password:
            user = self.repo.set_password(user, password)
        if groups is not None:
            user.groups.set(groups)
        if tipos is not None:
            user.tipos_usuario.set(tipos)
        return user

    # ---- Lectura ----
    def get(self, user_id: Any):
        return self.repo.get_by_id(user_id)

    def list(self, *, activo: Optional[bool] = None, is_active: Optional[bool] = None):
        return self.repo.list(activo=activo, is_active=is_active)


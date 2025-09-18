from __future__ import annotations
from typing import Optional
from hashlib import sha256
from django.utils import timezone
from django.db import transaction

from core.models import ApiKeySystem, System

class ApiKeySystemRepository:
    """Acceso a almacenamiento de ApiKeySystem."""

    @staticmethod
    def create(system: System, name: str | None, raw_key: str, key_prefix: str, expires_at=None) -> ApiKeySystem:
        hashed_key = sha256(raw_key.encode('utf-8')).hexdigest()
        return ApiKeySystem.objects.create(
            system=system,
            name=name,
            key_prefix=key_prefix,
            hashed_key=hashed_key,
            expires_at=expires_at,
        )

    @staticmethod
    def get_active_by_prefix(system: System, key_prefix: str) -> Optional[ApiKeySystem]:
        return ApiKeySystem.objects.filter(system=system, key_prefix=key_prefix, is_active=True).first()

    @staticmethod
    def verify_and_touch(system: System, presented_key: str) -> bool:
        if not presented_key or '.' not in presented_key:
            return False
        prefix, _secret = presented_key.split('.', 1)
        inst = ApiKeySystemRepository.get_active_by_prefix(system, prefix)
        if not inst:
            return False
        candidate_hash = sha256(presented_key.encode('utf-8')).hexdigest()
        if candidate_hash != inst.hashed_key:
            return False
        if inst.expires_at and inst.expires_at < timezone.now():
            return False
        inst.mark_used()
        return True

    @staticmethod
    @transaction.atomic
    def revoke_all(system: System):
        ApiKeySystem.objects.filter(system=system, is_active=True).update(is_active=False, revoked_at=timezone.now())

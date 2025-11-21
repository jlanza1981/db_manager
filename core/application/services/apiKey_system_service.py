from __future__ import annotations
from dataclasses import dataclass
from typing import Optional
import secrets
from datetime import timedelta
from django.utils import timezone

from core.models import System
from core.infrastructure.repositories.apiKey_system_repository import ApiKeySystemRepository


@dataclass
class GeneratedApiKey:
    system_id: int
    name: Optional[str]
    key: str  # valor completo que se entrega solo una vez
    prefix: str
    expires_at: Optional[str]


class ApiKeySystemService:
    DEFAULT_BYTES = 32  # 256 bits

    @staticmethod
    def generate(system: System, name: str | None = None, expires_in_hours: int | None = None) -> GeneratedApiKey:
        prefix = secrets.token_hex(8)  # 16 chars
        secret = secrets.token_urlsafe(ApiKeySystemService.DEFAULT_BYTES)
        full_key = f"{prefix}.{secret}"
        expires_at = None
        if expires_in_hours:
            expires_at = timezone.now() + timedelta(hours=expires_in_hours)
        ApiKeySystemRepository.create(system, name, full_key, prefix, expires_at)
        return GeneratedApiKey(system_id=system.id, name=name, key=full_key, prefix=prefix, expires_at=expires_at.isoformat() if expires_at else None)

    @staticmethod
    def verify(system: System, presented_key: str) -> bool:
        return ApiKeySystemRepository.verify_and_touch(system, presented_key)

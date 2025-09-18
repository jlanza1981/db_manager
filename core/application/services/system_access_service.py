from __future__ import annotations
from typing import Optional
from core.models import System
from core.application.services.apiKey_system_service import ApiKeySystemService

class SystemAccessError(Exception):
    """Errores de validación de System + API Key."""
    code: str
    def __init__(self, code: str, message: str):
        super().__init__(message)
        self.code = code

class SystemAccessService:
    @staticmethod
    def validate(system_id: int, api_key: str) -> Optional[System]:
        if not system_id or not api_key:
            return None
        try:
            system = System.objects.get(pk=system_id)
        except System.DoesNotExist:
            return None
        if not ApiKeySystemService.verify(system, api_key):
            return None
        return system

    @staticmethod
    def assert_valid(system_id: int, api_key: str) -> System:
        if not system_id or not api_key:
            raise SystemAccessError('missing_params', 'Faltan system_id o api_key')
        try:
            system = System.objects.get(pk=system_id)
        except System.DoesNotExist:
            raise SystemAccessError('system_not_found', 'Sistema no existe')
        if not ApiKeySystemService.verify(system, api_key):
            raise SystemAccessError('invalid_api_key', 'API Key inválida')
        return system


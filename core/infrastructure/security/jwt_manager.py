from typing import Dict, Any

import jwt
from jwt import decode, exceptions
import uuid
from datetime import datetime, timedelta, timezone
from django.conf import settings
from django.contrib.auth import get_user_model
from core.models import System

User = get_user_model()

DEFAULT_EXP_MINUTES = getattr(settings, 'JWT_EXP_MINUTES', 60)
ALGORITHM = getattr(settings, 'JWT_ALGORITHM', 'HS256')
ISSUER = getattr(settings, 'JWT_ISSUER', 'db_manager')
SECRET = getattr(settings, 'JWT_SECRET', settings.SECRET_KEY)
class JwtManager:

    @staticmethod
    def generate(user: User, system: System, exp_minutes: int | None = None) -> str:
        now = datetime.now(timezone.utc)
        exp_delta = timedelta(minutes=exp_minutes or DEFAULT_EXP_MINUTES)
        payload = {
            'iss': ISSUER,
            'sub': str(user.id),
            'system': system.tipo,
            'email': user.email,
            'iat': int(now.timestamp()),
            'exp': int((now + exp_delta).timestamp()),
            'jti': str(uuid.uuid4()),
        }
        token = jwt.encode(payload, SECRET, algorithm=ALGORITHM)
        return token

    @staticmethod
    def decode(token: str) -> dict | None:
        try:
            return jwt.decode(token, SECRET, algorithms=[ALGORITHM], options={'require': ['exp', 'iat', 'sub']})
        except jwt.PyJWTError:
            return None

    def verify(token: str) -> Dict[str, Any]:
        """Verifica la validez de un token JWT."""
        try:
            payload = decode(token, settings.SECRET_KEY, algorithms=["HS256"])
            return {"success": True, "payload": payload}
        except exceptions.ExpiredSignatureError:
            return {"success": False, "error": "token_expirado"}
        except exceptions.InvalidTokenError:
            return {"success": False, "error": "token_invalido"}

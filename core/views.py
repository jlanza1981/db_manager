from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser
from rest_framework import status
from django.shortcuts import get_object_or_404

from core.application.services.apiKey_system_service import ApiKeySystemService
from core.models import System



class GenerateApiKeyView(APIView):
    permission_classes = [IsAdminUser]

    def post(self, request, *args, **kwargs):
        system_id = request.data.get('system_id')
        if not system_id:
            return Response({'detail': 'system_id requerido'}, status=status.HTTP_400_BAD_REQUEST)
        system = get_object_or_404(System, pk=system_id)
        name = request.data.get('name')
        expires_in_hours = request.data.get('expires_in_hours')
        try:
            expires_in_hours = int(expires_in_hours) if expires_in_hours is not None else None
        except ValueError:
            return Response({'detail': 'expires_in_hours debe ser entero'}, status=status.HTTP_400_BAD_REQUEST)
        generated = ApiKeySystemService.generate(system, name=name, expires_in_hours=expires_in_hours)
        return Response({
            'system_id': generated.system_id,
            'name': generated.name,
            'api_key': generated.key,  # mostrar solo una vez
            'prefix': generated.prefix,
            'expires_at': generated.expires_at,
        }, status=status.HTTP_201_CREATED)

from django.urls import path
from .views import GenerateApiKeyView

urlpatterns = [
    # Único endpoint público expuesto por ahora: generación de API Keys
    path('apikeys/generate/', GenerateApiKeyView.as_view(), name='core_generate_apikey'),
]


from geography.models import Cities
from geography.country_entity import CountryEntity

class CityEntity:
    def __init__(self, model_instance):
        self._model = model_instance

    @property
    def id(self):
        return self._model.id

    @property
    def name(self):
        return self._model.ciudad

    @property
    def country(self):
        return CountryEntity(self._model.pais)

    def __str__(self):
        return str(self._model)


from geography.models import Countries
from geography.continent_entity import ContinentEntity

class CountryEntity:
    def __init__(self, model_instance):
        self._model = model_instance

    @property
    def id(self):
        return self._model.id

    @property
    def name(self):
        return self._model.pais

    @property
    def code(self):
        return self._model.country_code

    @property
    def currency(self):
        return self._model.nombre_moneda

    @property
    def continent(self):
        if self._model.continente:
            return ContinentEntity(self._model.continente)
        return None

    def __str__(self):
        return str(self._model)


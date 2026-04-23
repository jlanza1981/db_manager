from typing import Dict


def convert_data_program_to_instance(repository, method_name, model_class, value) -> Dict:

    field_value = value

    # Si ya es una instancia del modelo, mantenerla
    instance = isinstance(field_value, model_class)
    if model_class and instance:
        return field_value

    # Si es un ID (int/str), obtener la instancia
    if repository and method_name:
        get_method = getattr(repository, method_name)
        instance = get_method(field_value)

    return instance


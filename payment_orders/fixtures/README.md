# Fixtures del Sistema de Pagos

Este directorio contiene los fixtures (datos iniciales) para el sistema de categorías y conceptos de pago.

## Archivos de Fixtures

Los fixtures están organizados en orden de carga:

1. **01_payment_categories.json** - Categorías de pago
   - PROGRAM (Dependiente de Programa)
   - INDEPENDENT (Independiente)
   - ACCOMMODATION (Alojamiento)
   - SERVICES (Servicios Adicionales)

2. **02_payment_concepts.json** - Conceptos atómicos de pago
   - C: Registro LC mundo
   - F: Booking Fee
   - I: Inscripción
   - M: Matrícula
   - E: Extensión de Matrícula
   - A: Abono de Matrícula
   - H: HomeStay
   - AH: Abono de Alojamiento
   - R: Airport Pick-up
   - D: Airport Drop-off
   - S: Seguro Médico
   - CL: Custodian Letter
   - ST: Student Services Fee
   - CF: Courier Fees
   - HS: Homestay Special Diet

3. **03_payment_types.json** - Tipos de pago (simples y combinados)
   - Actualiza los tipos existentes con categorías
   - Marca cuáles son combinados (is_combined=True)

4. **04_payment_type_concept_mappings.json** - Mapeos tipo→concepto
   - Define qué conceptos incluye cada tipo de pago
   - Para tipos combinados, mapea múltiples conceptos con orden

## Cómo Cargar los Fixtures

### Opción 1: Cargar todos los fixtures en orden
```bash
python manage.py loaddata payment_orders/fixtures/payment_categories.json
python manage.py loaddata payment_orders/fixtures/payment_concepts.json
python manage.py loaddata payment_orders/fixtures/03_payment_types.json
python manage.py loaddata payment_orders/fixtures/04_payment_type_concept_mappings.json
```

### Opción 2: Cargar todos de una vez
```bash
python manage.py loaddata \
    payment_orders/fixtures/payment_categories.json \
    payment_orders/fixtures/payment_concepts.json \
    payment_orders/fixtures/03_payment_types.json \
    payment_orders/fixtures/04_payment_type_concept_mappings.json
```

### Opción 3: Script automatizado (recomendado)
```bash
python manage.py shell < payment_orders/load_payment_fixtures.py
```

## Verificación

Después de cargar los fixtures, verifica que todo esté correcto:

```python
python manage.py shell
```

```python
from payment_orders.models import PaymentCategory, PaymentConcept, PaymentType, PaymentTypeConceptMapping

# Verificar categorías
print(f"Categorías: {PaymentCategory.objects.count()}")  # Debe ser 4

# Verificar conceptos
print(f"Conceptos: {PaymentConcept.objects.count()}")  # Debe ser 15

# Verificar tipos de pago
print(f"Tipos de pago: {PaymentType.objects.count()}")  # Debe ser 18

# Verificar mappings
print(f"Mappings: {PaymentTypeConceptMapping.objects.count()}")  # Debe ser 22

# Ver tipos combinados
combinados = PaymentType.objects.filter(is_combined=True)
for tipo in combinados:
    conceptos = tipo.get_concepts()
    print(f"{tipo.code}: {[c.code for c in conceptos]}")

# Salida esperada:
# B: ['I', 'M']
# BF: ['I', 'M', 'F']
# IF: ['I', 'F']
```

## Estructura de Datos

### PaymentCategory (4 registros)
```
ID | Code         | Name                        | Requires Program
---+--------------+-----------------------------+-----------------
1  | PROGRAM      | Dependiente de Programa     | True
2  | INDEPENDENT  | Independiente de Programa   | False
3  | ACCOMMODATION| Alojamiento                 | False
4  | SERVICES     | Servicios Adicionales       | False
```

### PaymentConcept (15 registros)
```
ID | Code | Name                    | Category
---+------+-------------------------+-------------
1  | C    | Registro LC mundo       | INDEPENDENT
2  | F    | Booking Fee             | ACCOMMODATION
3  | I    | Inscripción             | PROGRAM
4  | M    | Matrícula               | PROGRAM
5  | E    | Extensión de Matrícula  | PROGRAM
...
```

### PaymentType (18 registros)
```
ID | Code | Description                        | Category      | Combined
---+------+------------------------------------+---------------+---------
1  | C    | Registro LC mundo                  | INDEPENDENT   | No
2  | F    | Booking Fee                        | ACCOMMODATION | No
3  | I    | Inscripción                        | PROGRAM       | No
4  | M    | Matrícula                          | PROGRAM       | No
5  | B    | Inscripción y Matricula            | PROGRAM       | Sí
...
11 | BF   | Inscripción, Matricula y Booking   | PROGRAM       | Sí
13 | IF   | Inscripción y Booking Fee          | PROGRAM       | Sí
```

### PaymentTypeConceptMapping (22 registros)
```
Ejemplos de mappings:

Tipo B (Inscripción y Matrícula):
  - B → I (orden 1)
  - B → M (orden 2)

Tipo BF (Inscripción, Matrícula y Booking Fee):
  - BF → I (orden 1)
  - BF → M (orden 2)
  - BF → F (orden 3)

Tipo IF (Inscripción y Booking Fee):
  - IF → I (orden 1)
  - IF → F (orden 2)
```

## Notas Importantes

1. **Orden de carga**: Es importante cargar los fixtures en el orden indicado debido a las dependencias:
   - PaymentCategory primero (no tiene dependencias)
   - PaymentConcept segundo (depende de Category)
   - PaymentType tercero (depende de Category)
   - PaymentTypeConceptMapping último (depende de Type y Concept)

2. **IDs existentes**: Si ya tienes PaymentType en tu base de datos, el fixture 03 actualizará los registros existentes con las nuevas columnas (category, is_combined).

3. **Campos automáticos**: Los campos created_at y updated_at tienen valores de ejemplo. Django los actualizará automáticamente en operaciones futuras.

4. **Extensibilidad**: Para agregar nuevos conceptos o tipos:
   - Agrega el concepto en 02_payment_concepts.json
   - Agrega el tipo en 03_payment_types.json
   - Crea los mappings en 04_payment_type_concept_mappings.json

## Troubleshooting

### Error: "Integrity error"
Si obtienes errores de integridad, asegúrate de:
1. Haber ejecutado las migraciones primero: `python manage.py migrate`
2. Cargar los fixtures en el orden correcto
3. No tener conflictos con datos existentes

### Error: "No module named payment_orders"
Verifica que la app esté en INSTALLED_APPS en settings.py:
```python
INSTALLED_APPS = [
    ...
    'payment_orders',
    ...
]
```

### Limpiar y recargar
Si necesitas empezar desde cero:
```bash
# Eliminar datos (cuidado, esto borra TODO)
python manage.py flush

# O específicamente para payment_orders
python manage.py shell
>>> from payment_orders.models import PaymentTypeConceptMapping, PaymentType, PaymentConcept, PaymentCategory
>>> PaymentTypeConceptMapping.objects.all().delete()
>>> PaymentType.objects.all().delete()
>>> PaymentConcept.objects.all().delete()
>>> PaymentCategory.objects.all().delete()
>>> exit()

# Recargar fixtures
python manage.py loaddata payment_orders/fixtures/*.json
```

## Backup

Para exportar los datos actuales a fixtures:
```bash
python manage.py dumpdata payment_orders.PaymentCategory --indent 2 > payment_categories.json
python manage.py dumpdata payment_orders.PaymentConcept --indent 2 > payment_concepts.json
python manage.py dumpdata payment_orders.PaymentType --indent 2 > 03_payment_types.json
python manage.py dumpdata payment_orders.PaymentTypeConceptMapping --indent 2 > 04_payment_type_concept_mappings.json
```


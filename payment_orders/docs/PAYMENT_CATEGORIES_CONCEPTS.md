# Sistema de Categorías y Conceptos de Pago

## Descripción General

Este documento explica la nueva arquitectura para manejar tipos de pago, categorías y conceptos en el sistema.

## Estructura de Modelos

### 1. PaymentCategory (Categoría de Pago)
Define categorías generales para clasificar pagos:
- **PROGRAM**: Dependientes de programa académico (Inscripción, Matrícula, etc.)
- **INDEPENDENT**: Independientes de programa (Registro LC)
- **ACCOMMODATION**: Relacionados con alojamiento (Booking Fee, HomeStay)
- **SERVICES**: Servicios adicionales (Traslados, seguros, etc.)

### 2. PaymentConcept (Concepto de Pago)
Conceptos atómicos/básicos que se pueden facturar individualmente:
- C = Registro LC mundo
- F = Booking Fee
- I = Inscripción
- M = Matrícula
- E = Extensión de Matrícula
- A = Abono de Matrícula
- H = HomeStay
- etc.

Cada concepto está asociado a una categoría.

**Campos importantes:**
- `requires_program`: Indica si el concepto requiere un programa asociado

### 3. PaymentType (Tipo de Pago)
Tipos de pago que pueden ser:
- **Simples**: Un solo concepto (ej: "M" = Matrícula)
- **Combinados**: Múltiples conceptos (ej: "B" = Inscripción + Matrícula)

**Campos importantes:**
- `is_combined`: Indica si es un tipo combinado
- `concepts`: Relación ManyToMany con PaymentConcept

### 4. PaymentTypeConceptMapping
Tabla intermedia que mapea qué conceptos incluye cada tipo de pago.
Permite definir el orden en que se aplican.

### 5. PaymentOrderDetails (Detalle de Orden)
Cada detalle representa **un concepto facturado**.

**Nuevo campo:**
- `concept`: Referencia al concepto específico que se está facturando

## Cómo Funciona

### Pagos Simples
Cuando creas un pago simple (ej: solo Matrícula):
```python
from payment_orders.models import PaymentOrder, PaymentType, PaymentOrderDetails

payment_type = PaymentType.objects.get(code='M')  # Matrícula
order = PaymentOrder.objects.get(id=123)

# Se crea UN solo detalle
details = PaymentOrderDetails.create_from_payment_type(
    payment_order=order,
    payment_type=payment_type,
    amount=Decimal('1000.00'),
    discount_type='percentage',
    discount_amount=Decimal('10.00')
)
# Resultado: 1 detalle con concepto "Matrícula"
```

### Pagos Combinados
Cuando creas un pago combinado (ej: Inscripción + Matrícula):
```python
payment_type = PaymentType.objects.get(code='B')  # Inscripción y Matrícula
order = PaymentOrder.objects.get(id=123)

# Se crean MÚLTIPLES detalles automáticamente
details = PaymentOrderDetails.create_from_payment_type(
    payment_order=order,
    payment_type=payment_type,
    amount=Decimal('1000.00'),  # Se divide entre los conceptos
    discount_type='percentage',
    discount_amount=Decimal('10.00')  # Se divide entre los conceptos
)
# Resultado: 
# - 1 detalle con concepto "Inscripción" ($500 - 10%)
# - 1 detalle con concepto "Matrícula" ($500 - 10%)
```

### Ejemplo: BF (Inscripción + Matrícula + Booking Fee)
```python
payment_type = PaymentType.objects.get(code='BF')
order = PaymentOrder.objects.get(id=123)

details = PaymentOrderDetails.create_from_payment_type(
    payment_order=order,
    payment_type=payment_type,
    amount=Decimal('1500.00')
)
# Resultado: 3 detalles
# - Inscripción: $500
# - Matrícula: $500
# - Booking Fee: $500
```

## Filtrar por Categoría

### Obtener solo pagos dependientes de programa:
```python
from payment_orders.models import PaymentType, PaymentCategory

program_category = PaymentCategory.objects.get(code='PROGRAM')
program_types = PaymentType.objects.filter(category=program_category)
```

### Obtener solo pagos independientes:
```python
independent_category = PaymentCategory.objects.get(code='INDEPENDENT')
independent_types = PaymentType.objects.filter(category=independent_category)
```

### Verificar si un concepto requiere programa:
```python
payment_concept = PaymentConcept.objects.get(code='M')
if payment_concept.requires_program:
    # Validar que existe programa asociado
    pass
```

## Consultas Útiles

### Ver todos los conceptos de un tipo de pago:
```python
payment_type = PaymentType.objects.get(code='B')
concepts = payment_type.get_concepts()
for concept in concepts:
    print(f"- {concept.name}")
```

### Ver detalles agrupados por concepto:
```python
from django.db.models import Sum

order = PaymentOrder.objects.get(id=123)
details_by_concept = order.payment_order_details.values(
    'concept__name'
).annotate(
    total=Sum('sub_total')
)
```

## Migración de Datos Existentes

La migración `populate_payment_categories_concepts.py` se encarga de:
1. Crear las categorías predefinidas
2. Crear todos los conceptos atómicos
3. Actualizar los PaymentType existentes con su categoría
4. Crear los mappings entre tipos y conceptos

**Para ejecutar:**
```bash
python manage.py makemigrations
python manage.py migrate
```

## Ventajas de esta Arquitectura

1. **Separación de responsabilidades**: 
   - Categorías para filtrar y organizar
   - Conceptos para facturación detallada
   - Tipos para agrupar lógicamente

2. **Flexibilidad**: 
   - Fácil crear nuevos tipos combinados
   - Fácil modificar qué conceptos incluye cada tipo

3. **Trazabilidad**: 
   - Cada detalle de orden sabe exactamente qué concepto está facturando
   - Reportes más precisos por concepto

4. **Validación automática**: 
   - El sistema sabe qué tipos requieren programa
   - Validaciones centralizadas

5. **Facturación detallada**: 
   - Los pagos combinados se desglosan automáticamente
   - Cada concepto se factura por separado en la orden

## Notas Importantes

- **Backward compatibility**: El campo `combined_codes` se mantiene por compatibilidad
- **Método estático**: Usa `PaymentOrderDetails.create_from_payment_type()` en lugar de crear detalles manualmente
- **División de montos**: Los montos y descuentos se dividen equitativamente entre conceptos
- **Orden de conceptos**: Usa el campo `order` en PaymentTypeConceptMapping para definir secuencia


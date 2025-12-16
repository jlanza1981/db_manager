# 🚀 GUÍA DE IMPLEMENTACIÓN COMPLETA

## Paso a Paso para Implementar el Sistema de Pagos

---

## PASO 1: Crear las Migraciones

```bash
python manage.py makemigrations payment_orders
```

**Salida esperada:**
```
Migrations for 'payment_orders':
  payment_orders\migrations\0XXX_auto_XXXXXXXX_XXXX.py
    - Create model PaymentCategory
    - Create model PaymentConcept
    - Add field category to paymenttype
    - Add field is_combined to paymenttype
    - Create model PaymentTypeConceptMapping
    - Add field concept to paymentorderdetails
```

---

## PASO 2: Aplicar las Migraciones

```bash
python manage.py migrate payment_orders
```

**Salida esperada:**
```
Operations to perform:
  Apply all migrations: payment_orders
Running migrations:
  Applying payment_orders.0XXX_auto_XXXXXXXX_XXXX... OK
```

---

## PASO 3: Cargar los Fixtures

### Opción A: Script Automatizado (Recomendado) ✅

```bash
python payment_orders/load_payment_fixtures.py
```

**Salida esperada:**
```
================================================================================
🚀 CARGA DE FIXTURES DEL SISTEMA DE PAGOS
================================================================================

📊 Estado actual de la base de datos:
   - PaymentCategory: 0 registros
   - PaymentConcept: 0 registros
   - PaymentType: 18 registros
   - PaymentTypeConceptMapping: 0 registros

================================================================================
📦 Cargando fixtures...
================================================================================

⏳ Cargando Categorías de Pago...
   Archivo: 01_payment_categories.json
   ✅ Categorías de Pago cargado correctamente

⏳ Cargando Conceptos de Pago...
   Archivo: 02_payment_concepts.json
   ✅ Conceptos de Pago cargado correctamente

⏳ Cargando Tipos de Pago...
   Archivo: 03_payment_types.json
   ✅ Tipos de Pago cargado correctamente

⏳ Cargando Mapeos Tipo→Concepto...
   Archivo: 04_payment_type_concept_mappings.json
   ✅ Mapeos Tipo→Concepto cargado correctamente

================================================================================
✅ FIXTURES CARGADOS EXITOSAMENTE
================================================================================

📊 Estado actual de la base de datos:
   - PaymentCategory: 4 registros
   - PaymentConcept: 15 registros
   - PaymentType: 18 registros
   - PaymentTypeConceptMapping: 22 registros

================================================================================
🔍 Verificación de Tipos Combinados:
================================================================================

   B - Inscripción y Matricula
   └─ Conceptos: I, M

   BF - Inscripción, Matricula y Booking Fee
   └─ Conceptos: I, M, F

   IF - Inscripción y Booking Fee
   └─ Conceptos: I, F

================================================================================
🎉 ¡Proceso completado exitosamente!
================================================================================
```

### Opción B: Comandos Individuales

```bash
python manage.py loaddata payment_orders/fixtures/payment_categories.json
python manage.py loaddata payment_orders/fixtures/payment_concepts.json
python manage.py loaddata payment_orders/fixtures/03_payment_types.json
python manage.py loaddata payment_orders/fixtures/04_payment_type_concept_mappings.json
```

---

## PASO 4: Verificar la Instalación

Abre el shell de Django:

```bash
python manage.py shell
```

Ejecuta estos comandos de verificación:

```python
from payment_orders.models import PaymentCategory, PaymentConcept, PaymentType, PaymentTypeConceptMapping

# Verificar conteos
print("=" * 60)
print("VERIFICACIÓN DE DATOS")
print("=" * 60)
print(f"PaymentCategory: {PaymentCategory.objects.count()} (esperado: 4)")
print(f"PaymentConcept: {PaymentConcept.objects.count()} (esperado: 15)")
print(f"PaymentType: {PaymentType.objects.count()} (esperado: 18)")
print(f"PaymentTypeConceptMapping: {PaymentTypeConceptMapping.objects.count()} (esperado: 22)")

# Verificar tipos combinados
print("\n" + "=" * 60)
print("TIPOS COMBINADOS")
print("=" * 60)
for pt in PaymentType.objects.filter(is_combined=True):
    concepts = pt.get_concepts()
    codes = [c.code for c in concepts]
    print(f"{pt.code}: {' + '.join(codes)}")

# Verificar categorías
print("\n" + "=" * 60)
print("CATEGORÍAS")
print("=" * 60)
for cat in PaymentCategory.objects.all():
    req = "Sí" if cat.requires_program else "No"
    print(f"{cat.code}: {cat.name} (Requiere programa: {req})")
```

**Salida esperada:**
```
============================================================
VERIFICACIÓN DE DATOS
============================================================
PaymentCategory: 4 (esperado: 4)
PaymentConcept: 15 (esperado: 15)
PaymentType: 18 (esperado: 18)
PaymentTypeConceptMapping: 22 (esperado: 22)

============================================================
TIPOS COMBINADOS
============================================================
B: I + M
BF: I + M + F
IF: I + F

============================================================
CATEGORÍAS
============================================================
PROGRAM: Dependiente de Programa (Requiere programa: Sí)
INDEPENDENT: Independiente de Programa (Requiere programa: No)
ACCOMMODATION: Alojamiento (Requiere programa: No)
SERVICES: Servicios Adicionales (Requiere programa: No)
```

---

## PASO 5: Probar el Sistema

Crea una orden de pago de prueba:

```python
from decimal import Decimal
from payment_orders.models import PaymentOrder, PaymentType, PaymentOrderDetails
from core.models import User

# Obtener o crear una orden
student = User.objects.first()
advisor = User.objects.first()

order = PaymentOrder.objects.create(
    student=student,
    advisor=advisor,
    total_order=Decimal('2000.00')
)

print(f"Orden creada: {order.order_number}")

# Prueba 1: Tipo combinado
print("\n" + "=" * 60)
print("PRUEBA 1: Tipo Combinado (B)")
print("=" * 60)

payment_type_b = PaymentType.objects.get(code='B')
print(f"Tipo: {payment_type_b.description}")
print(f"Es combinado: {payment_type_b.is_combined}")

details = PaymentOrderDetails.create_from_payment_type(
    payment_order=order,
    payment_type=payment_type_b,
    amount=Decimal('2000.00'),
    discount_type='percentage',
    discount_amount=Decimal('10.00')
)

print(f"\nDetalles creados: {len(details)}")
for detail in details:
    print(f"  • {detail.concept.name}: ${detail.amount} - {detail.discount_amount}% = ${detail.sub_total}")

# Prueba 2: Tipo simple
print("\n" + "=" * 60)
print("PRUEBA 2: Tipo Simple (H)")
print("=" * 60)

payment_type_h = PaymentType.objects.get(code='H')
print(f"Tipo: {payment_type_h.description}")
print(f"Es combinado: {payment_type_h.is_combined}")

details2 = PaymentOrderDetails.create_from_payment_type(
    payment_order=order,
    payment_type=payment_type_h,
    amount=Decimal('800.00')
)

print(f"\nDetalles creados: {len(details2)}")
for detail in details2:
    print(f"  • {detail.concept.name}: ${detail.sub_total}")

# Ver todos los detalles de la orden
print("\n" + "=" * 60)
print("TODOS LOS DETALLES DE LA ORDEN")
print("=" * 60)

all_details = order.payment_order_details.all()
print(f"\nTotal de detalles: {all_details.count()}")
print("\nDesglose:")

for detail in all_details:
    tipo = detail.payment_type.code
    concepto = detail.concept.name
    subtotal = detail.sub_total
    print(f"  {tipo} → {concepto}: ${subtotal}")

total = sum(d.sub_total for d in all_details)
print(f"\nTotal orden: ${total}")
```

**Salida esperada:**
```
Orden creada: PO-00001

============================================================
PRUEBA 1: Tipo Combinado (B)
============================================================
Tipo: Inscripción y Matricula
Es combinado: True

Detalles creados: 2
  • Inscripción: $1000.00 - 10% = $900.00
  • Matrícula: $1000.00 - 10% = $900.00

============================================================
PRUEBA 2: Tipo Simple (H)
============================================================
Tipo: HomeStay (Alojamiento)
Es combinado: False

Detalles creados: 1
  • HomeStay: $800.00

============================================================
TODOS LOS DETALLES DE LA ORDEN
============================================================

Total de detalles: 3

Desglose:
  B → Inscripción: $900.00
  B → Matrícula: $900.00
  H → HomeStay: $800.00

Total orden: $2600.00
```

---

## PASO 6: Registrar en Django Admin (Opcional)

Crea o actualiza `payment_orders/admin.py`:

```python
from django.contrib import admin
from .models import (
    PaymentCategory, 
    PaymentConcept, 
    PaymentType, 
    PaymentTypeConceptMapping,
    PaymentOrderDetails
)

@admin.register(PaymentCategory)
class PaymentCategoryAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'category_type', 'requires_program']
    list_filter = ['requires_program', 'category_type']
    search_fields = ['name', 'code']

@admin.register(PaymentConcept)
class PaymentConceptAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'category', 'is_active']
    list_filter = ['category', 'is_active']
    search_fields = ['name', 'code']

class PaymentTypeConceptMappingInline(admin.TabularInline):
    model = PaymentTypeConceptMapping
    extra = 1

@admin.register(PaymentType)
class PaymentTypeAdmin(admin.ModelAdmin):
    list_display = ['code', 'description', 'category', 'is_combined']
    list_filter = ['category', 'is_combined']
    search_fields = ['code', 'description']
    inlines = [PaymentTypeConceptMappingInline]

@admin.register(PaymentOrderDetails)
class PaymentOrderDetailsAdmin(admin.ModelAdmin):
    list_display = ['payment_order', 'payment_type', 'concept', 'amount', 'sub_total']
    list_filter = ['payment_type', 'concept']
    search_fields = ['payment_order__order_number']
```

---

## PASO 7: Actualizar tu Código Existente

### Antes (código viejo):
```python
# ❌ No hagas esto
PaymentOrderDetails.objects.create(
    payment_order=order,
    payment_type=payment_type,
    amount=2000.00,
    discount_type='percentage',
    discount_amount=10.00
)
```

### Después (código nuevo):
```python
# ✅ Usa esto
PaymentOrderDetails.create_from_payment_type(
    payment_order=order,
    payment_type=payment_type,
    amount=Decimal('2000.00'),
    discount_type='percentage',
    discount_amount=Decimal('10.00')
)
```

---

## Checklist Final

- [ ] ✅ Migraciones creadas (`makemigrations`)
- [ ] ✅ Migraciones aplicadas (`migrate`)
- [ ] ✅ Fixtures cargados (script o manual)
- [ ] ✅ Verificación exitosa (shell)
- [ ] ✅ Pruebas realizadas
- [ ] ✅ Admin configurado (opcional)
- [ ] ✅ Código actualizado para usar `create_from_payment_type()`

---

## Troubleshooting

### Problema: "No such table: payment_category"
**Solución:** Ejecuta las migraciones primero
```bash
python manage.py migrate payment_orders
```

### Problema: "Integrity error: UNIQUE constraint failed"
**Solución:** Los datos ya existen. Limpia primero:
```python
python manage.py shell
>>> from payment_orders.models import *
>>> PaymentTypeConceptMapping.objects.all().delete()
>>> PaymentConcept.objects.all().delete()
>>> PaymentCategory.objects.all().delete()
>>> exit()
```
Luego recarga los fixtures.

### Problema: "Object has no attribute 'get_concepts'"
**Solución:** Ejecuta las migraciones para actualizar el modelo PaymentType.

---

## Recursos

- **Documentación completa:** `payment_orders/RESPUESTA_EJECUTIVA.md`
- **Diagramas:** `payment_orders/DIAGRAMA_ARQUITECTURA.md`
- **Comparación de enfoques:** `payment_orders/ARQUITECTURA_COMPARACION.md`
- **Guía de uso:** `payment_orders/PAYMENT_CATEGORIES_CONCEPTS.md`
- **Ejemplos:** `payment_orders/examples_payment_system.py`
- **Demos:** `payment_orders/demo_comparacion_enfoques.py`

---

## ¡Listo!

Tu sistema de pagos híbrido está completamente implementado y listo para usar. 🎉

**Recuerda:** Siempre usa `PaymentOrderDetails.create_from_payment_type()` para aprovechar la descomposición automática de tipos combinados.


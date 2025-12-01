# 🔗 Mapeo Completo: PaymentType ↔ PaymentConcept

## Tabla de Correspondencia Completa

| PaymentType | Código | Descripción | Conceptos Incluidos | Combinado |
|-------------|--------|-------------|---------------------|-----------|
| **1** | C | Registro LC mundo | C (Registro LC) | ❌ No |
| **2** | F | Booking Fee | F (Booking Fee) | ❌ No |
| **3** | I | Inscripción | I (Inscripción) | ❌ No |
| **4** | M | Matrícula | M (Matrícula) | ❌ No |
| **5** | **B** | **Inscripción y Matrícula** | **I + M** | ✅ **Sí** |
| **6** | E | Extensión de Matrícula | E (Extensión) | ❌ No |
| **7** | A | Abono de Matrícula | A (Abono Matrícula) | ❌ No |
| **8** | H | HomeStay | H (HomeStay) | ❌ No |
| **9** | R | Airport Pick-up | R (Pick-up) | ❌ No |
| **10** | D | Airport Drop-off | D (Drop-off) | ❌ No |
| **11** | **BF** | **Inscripción, Matrícula y Booking** | **I + M + F** | ✅ **Sí** |
| **12** | AH | Abono de Alojamiento | AH (Abono Alojamiento) | ❌ No |
| **13** | **IF** | **Inscripción y Booking Fee** | **I + F** | ✅ **Sí** |
| **14** | S | Seguro Médico | S (Seguro) | ❌ No |
| **15** | CL | Custodian Letter | CL (Custodian) | ❌ No |
| **16** | ST | Student Services Fee | ST (Student Services) | ❌ No |
| **17** | CF | Courier Fees | CF (Courier) | ❌ No |
| **18** | HS | Homestay Special Diet | HS (Special Diet) | ❌ No |

---

## Detalle de Tipos Combinados

### 🔸 Tipo B (pk=5): Inscripción y Matrícula

```
PaymentType #5 (B)
│
├─ PaymentConcept #3 (I) - Inscripción        [orden: 1]
└─ PaymentConcept #4 (M) - Matrícula          [orden: 2]
```

**Mappings en el fixture:**
```json
{ "pk": 5, "payment_type": 5, "concept": 3, "order": 1 }  // B → I
{ "pk": 6, "payment_type": 5, "concept": 4, "order": 2 }  // B → M
```

**Resultado:**
```python
PaymentType.objects.get(code='B').get_concepts()
# → [Inscripción, Matrícula]
```

---

### 🔸 Tipo BF (pk=11): Inscripción, Matrícula y Booking Fee

```
PaymentType #11 (BF)
│
├─ PaymentConcept #3 (I) - Inscripción        [orden: 1]
├─ PaymentConcept #4 (M) - Matrícula          [orden: 2]
└─ PaymentConcept #2 (F) - Booking Fee        [orden: 3]
```

**Mappings en el fixture:**
```json
{ "pk": 12, "payment_type": 11, "concept": 3, "order": 1 }  // BF → I
{ "pk": 13, "payment_type": 11, "concept": 4, "order": 2 }  // BF → M
{ "pk": 14, "payment_type": 11, "concept": 2, "order": 3 }  // BF → F
```

**Resultado:**
```python
PaymentType.objects.get(code='BF').get_concepts()
# → [Inscripción, Matrícula, Booking Fee]
```

---

### 🔸 Tipo IF (pk=13): Inscripción y Booking Fee

```
PaymentType #13 (IF)
│
├─ PaymentConcept #3 (I) - Inscripción        [orden: 1]
└─ PaymentConcept #2 (F) - Booking Fee        [orden: 2]
```

**Mappings en el fixture:**
```json
{ "pk": 16, "payment_type": 13, "concept": 3, "order": 1 }  // IF → I
{ "pk": 17, "payment_type": 13, "concept": 2, "order": 2 }  // IF → F
```

**Resultado:**
```python
PaymentType.objects.get(code='IF').get_concepts()
# → [Inscripción, Booking Fee]
```

---

## Mappings Completos en el Fixture

### Archivo: `04_payment_type_concept_mappings.json`

```
22 registros totales:

Tipos Simples (15 mappings - uno a uno):
  1. Type  1 (C)  → Concept  1 (C)
  2. Type  2 (F)  → Concept  2 (F)
  3. Type  3 (I)  → Concept  3 (I)
  4. Type  4 (M)  → Concept  4 (M)
  7. Type  6 (E)  → Concept  5 (E)
  8. Type  7 (A)  → Concept  6 (A)
  9. Type  8 (H)  → Concept  7 (H)
 10. Type  9 (R)  → Concept  9 (R)
 11. Type 10 (D)  → Concept 10 (D)
 15. Type 12 (AH) → Concept  8 (AH)
 18. Type 14 (S)  → Concept 11 (S)
 19. Type 15 (CL) → Concept 12 (CL)
 20. Type 16 (ST) → Concept 13 (ST)
 21. Type 17 (CF) → Concept 14 (CF)
 22. Type 18 (HS) → Concept 15 (HS)

Tipos Combinados (7 mappings - uno a muchos):
  5. Type  5 (B)  → Concept  3 (I)  [orden 1]
  6. Type  5 (B)  → Concept  4 (M)  [orden 2]

 12. Type 11 (BF) → Concept  3 (I)  [orden 1]
 13. Type 11 (BF) → Concept  4 (M)  [orden 2]
 14. Type 11 (BF) → Concept  2 (F)  [orden 3]

 16. Type 13 (IF) → Concept  3 (I)  [orden 1]
 17. Type 13 (IF) → Concept  2 (F)  [orden 2]
```

---

## Ejemplo de Uso en Código

```python
from payment_orders.models import PaymentType, PaymentOrderDetails
from decimal import Decimal

# Obtener tipo combinado
tipo_bf = PaymentType.objects.get(code='BF')

print(f"Tipo: {tipo_bf.description}")
print(f"Es combinado: {tipo_bf.is_combined}")
print(f"Categoría: {tipo_bf.category.name}")

# Ver conceptos incluidos
conceptos = tipo_bf.get_concepts()
print("\nConceptos incluidos:")
for concepto in conceptos:
    print(f"  - {concepto.code}: {concepto.name}")

# Salida:
# Tipo: Inscripción, Matricula y Booking Fee
# Es combinado: True
# Categoría: Dependiente de Programa
#
# Conceptos incluidos:
#   - I: Inscripción
#   - M: Matrícula
#   - F: Booking Fee

# Crear detalles automáticamente
details = PaymentOrderDetails.create_from_payment_type(
    payment_order=order,
    payment_type=tipo_bf,
    amount=Decimal('3000.00')
)

# Se crean 3 detalles automáticamente (uno por concepto)
print(f"\nDetalles creados: {len(details)}")
for detail in details:
    print(f"  {detail.concept.name}: ${detail.sub_total}")

# Salida:
# Detalles creados: 3
#   Inscripción: $1000.00
#   Matrícula: $1000.00
#   Booking Fee: $1000.00
```

---

## Validación de Datos

Después de cargar los fixtures, ejecuta:

```python
from payment_orders.models import PaymentType

print("Verificación de Tipos Combinados:\n")

# Tipo B
tipo_b = PaymentType.objects.get(code='B')
assert tipo_b.is_combined == True
concepts_b = [c.code for c in tipo_b.get_concepts()]
assert concepts_b == ['I', 'M']
print(f"✓ B: {concepts_b}")

# Tipo BF
tipo_bf = PaymentType.objects.get(code='BF')
assert tipo_bf.is_combined == True
concepts_bf = [c.code for c in tipo_bf.get_concepts()]
assert concepts_bf == ['I', 'M', 'F']
print(f"✓ BF: {concepts_bf}")

# Tipo IF
tipo_if = PaymentType.objects.get(code='IF')
assert tipo_if.is_combined == True
concepts_if = [c.code for c in tipo_if.get_concepts()]
assert concepts_if == ['I', 'F']
print(f"✓ IF: {concepts_if}")

print("\n¡Todos los mappings son correctos! ✅")
```

---

## Resumen

✅ **18 PaymentTypes** definidos  
✅ **15 PaymentConcepts** definidos  
✅ **22 Mappings** creados (15 simples + 7 combinados)  
✅ **3 Tipos Combinados** funcionando (B, BF, IF)  
✅ **Campo `concepts`** se construye automáticamente vía mappings  

**No es necesario agregar el campo `concepts` en el fixture de PaymentType.**  
**Django lo construye automáticamente desde PaymentTypeConceptMapping.** 🎯


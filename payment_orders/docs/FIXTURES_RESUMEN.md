# 📦 FIXTURES CREADOS - Sistema de Pagos

## Archivos Generados

✅ **5 archivos de fixtures** han sido creados en `payment_orders/fixtures/`:

### 1. `01_payment_categories.json` (4 registros)
Categorías de clasificación de pagos:

| ID | Código        | Nombre                      | Requiere Programa |
|----|---------------|-----------------------------|-------------------|
| 1  | PROGRAM       | Dependiente de Programa     | ✓ Sí              |
| 2  | INDEPENDENT   | Independiente de Programa   | ✗ No              |
| 3  | ACCOMMODATION | Alojamiento                 | ✗ No              |
| 4  | SERVICES      | Servicios Adicionales       | ✗ No              |

---

### 2. `02_payment_concepts.json` (15 registros)
Conceptos atómicos facturables:

| ID | Código | Nombre                      | Categoría      |
|----|--------|-----------------------------|----------------|
| 1  | C      | Registro LC mundo           | INDEPENDENT    |
| 2  | F      | Booking Fee                 | ACCOMMODATION  |
| 3  | I      | Inscripción                 | PROGRAM        |
| 4  | M      | Matrícula                   | PROGRAM        |
| 5  | E      | Extensión de Matrícula      | PROGRAM        |
| 6  | A      | Abono de Matrícula          | PROGRAM        |
| 7  | H      | HomeStay                    | ACCOMMODATION  |
| 8  | AH     | Abono de Alojamiento        | ACCOMMODATION  |
| 9  | R      | Airport Pick-up             | SERVICES       |
| 10 | D      | Airport Drop-off            | SERVICES       |
| 11 | S      | Seguro Médico               | SERVICES       |
| 12 | CL     | Custodian Letter            | SERVICES       |
| 13 | ST     | Student Services Fee        | SERVICES       |
| 14 | CF     | Courier Fees                | SERVICES       |
| 15 | HS     | Homestay Special Diet       | ACCOMMODATION  |

---

### 3. `03_payment_types.json` (18 registros)
Tipos de pago (simples y combinados):

#### Tipos Simples (13):
| Código | Descripción                                    | Categoría      |
|--------|------------------------------------------------|----------------|
| C      | Registro LC mundo                              | INDEPENDENT    |
| F      | Booking Fee                                    | ACCOMMODATION  |
| I      | Inscripción                                    | PROGRAM        |
| M      | Matrícula                                      | PROGRAM        |
| E      | Extensión de Matrícula                         | PROGRAM        |
| A      | Abono de Matrícula                             | PROGRAM        |
| H      | HomeStay                                       | ACCOMMODATION  |
| AH     | Abono de Alojamiento                           | ACCOMMODATION  |
| R      | Airport Pick-up                                | SERVICES       |
| D      | Airport Drop-off                               | SERVICES       |
| S      | Seguro Médico                                  | SERVICES       |
| CL     | Custodian Letter                               | SERVICES       |
| ST     | Student Services Fee                           | SERVICES       |
| CF     | Courier Fees                                   | SERVICES       |
| HS     | Homestay Special Diet                          | ACCOMMODATION  |

#### Tipos Combinados (3):
| Código | Descripción                          | Conceptos Incluidos |
|--------|--------------------------------------|---------------------|
| B      | Inscripción y Matrícula              | I + M               |
| BF     | Inscripción, Matrícula y Booking Fee | I + M + F           |
| IF     | Inscripción y Booking Fee            | I + F               |

---

### 4. `04_payment_type_concept_mappings.json` (22 registros)
Mapeos entre tipos de pago y conceptos:

#### Mappings de Tipos Simples (1 concepto cada uno):
```
C  → C  (Registro LC)
F  → F  (Booking Fee)
I  → I  (Inscripción)
M  → M  (Matrícula)
E  → E  (Extensión)
A  → A  (Abono Matrícula)
H  → H  (HomeStay)
AH → AH (Abono Alojamiento)
R  → R  (Pick-up)
D  → D  (Drop-off)
S  → S  (Seguro)
CL → CL (Custodian Letter)
ST → ST (Student Services)
CF → CF (Courier)
HS → HS (Special Diet)
```

#### Mappings de Tipos Combinados (múltiples conceptos):
```
B (Inscripción y Matrícula):
  1. I (Inscripción)
  2. M (Matrícula)

BF (Inscripción, Matrícula y Booking):
  1. I (Inscripción)
  2. M (Matrícula)
  3. F (Booking Fee)

IF (Inscripción y Booking):
  1. I (Inscripción)
  2. F (Booking Fee)
```

---

### 5. `README.md`
Documentación completa sobre cómo usar los fixtures.

### 6. `load_payment_fixtures.py`
Script automatizado para cargar todos los fixtures.

---

## 🚀 Cómo Usar los Fixtures

### Opción 1: Script Automatizado (Recomendado)
```bash
python payment_orders/load_payment_fixtures.py
```

### Opción 2: Manualmente uno por uno
```bash
python manage.py loaddata payment_orders/fixtures/payment_categories.json
python manage.py loaddata payment_orders/fixtures/payment_concepts.json
python manage.py loaddata payment_orders/fixtures/03_payment_types.json
python manage.py loaddata payment_orders/fixtures/04_payment_type_concept_mappings.json
```

### Opción 3: Todos de una vez
```bash
python manage.py loaddata \
    payment_orders/fixtures/payment_categories.json \
    payment_orders/fixtures/payment_concepts.json \
    payment_orders/fixtures/03_payment_types.json \
    payment_orders/fixtures/04_payment_type_concept_mappings.json
```

---

## 📋 Checklist de Instalación

- [ ] 1. Ejecutar migraciones: `python manage.py makemigrations payment_orders`
- [ ] 2. Aplicar migraciones: `python manage.py migrate`
- [ ] 3. Cargar fixtures: `python payment_orders/load_payment_fixtures.py`
- [ ] 4. Verificar datos:
  ```python
  python manage.py shell
  >>> from payment_orders.models import PaymentCategory, PaymentConcept, PaymentType
  >>> PaymentCategory.objects.count()  # Debe ser 4
  >>> PaymentConcept.objects.count()   # Debe ser 15
  >>> PaymentType.objects.count()      # Debe ser 18
  ```

---

## 🎯 Ejemplo de Uso

Una vez cargados los fixtures, puedes usar el sistema así:

```python
from decimal import Decimal
from payment_orders.models import PaymentOrder, PaymentType, PaymentOrderDetails

# Obtener orden de pago existente
order = PaymentOrder.objects.get(order_number='PO-00123')

# Usuario selecciona tipo combinado "B" (Inscripción + Matrícula)
payment_type = PaymentType.objects.get(code='B')

# Sistema crea 2 detalles automáticamente
details = PaymentOrderDetails.create_from_payment_type(
    payment_order=order,
    payment_type=payment_type,
    amount=Decimal('2000.00'),
    discount_type='percentage',
    discount_amount=Decimal('10.00')
)

# Resultado:
# len(details) == 2
# Detail 1: payment_type=B, concept=I (Inscripción), amount=$900
# Detail 2: payment_type=B, concept=M (Matrícula), amount=$900
```

---

## 📊 Estadísticas de los Fixtures

```
Total de registros: 59

├─ PaymentCategory: 4
├─ PaymentConcept: 15
├─ PaymentType: 18 (actualizados)
│  ├─ Simples: 15
│  └─ Combinados: 3
└─ PaymentTypeConceptMapping: 22
   ├─ Simples (1→1): 15
   └─ Combinados (1→N): 7 mappings para 3 tipos
```

---

## 🔍 Verificación Rápida

Después de cargar, ejecuta:

```python
from payment_orders.models import PaymentType

# Ver tipos combinados
for pt in PaymentType.objects.filter(is_combined=True):
    concepts = pt.get_concepts()
    print(f"{pt.code}: {[c.code for c in concepts]}")

# Salida esperada:
# B: ['I', 'M']
# BF: ['I', 'M', 'F']
# IF: ['I', 'F']
```

---

## 📁 Estructura de Archivos

```
payment_orders/
├── fixtures/
│   ├── 01_payment_categories.json          ✅ Creado
│   ├── 02_payment_concepts.json            ✅ Creado
│   ├── 03_payment_types.json               ✅ Creado
│   ├── 04_payment_type_concept_mappings.json ✅ Creado
│   └── README.md                           ✅ Creado
├── load_payment_fixtures.py                ✅ Creado
└── models.py                               ✅ Actualizado
```

---

## ✅ TODO LISTO

Los fixtures están listos para ser cargados. Sigue el checklist de instalación y comienza a usar el sistema híbrido de pagos.

**Próximo paso:** Ejecuta `python payment_orders/load_payment_fixtures.py`


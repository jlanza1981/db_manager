# Migración del Campo `requires_program`

## Resumen del Cambio

Se ha movido el campo `requires_program` desde el modelo `PaymentCategory` hacia el modelo `PaymentConcept`.

## Justificación

### Problema Original
El campo `requires_program` estaba ubicado en `PaymentCategory`, lo cual presentaba una limitación conceptual:

- Una **categoría** agrupa conceptos similares de forma general (ej: "PROGRAMA", "SERVICIOS", etc.)
- Un **concepto** es la unidad específica de pago (ej: "Matrícula", "Inscripción", "Certificado")
- La lógica de negocio que determina si se necesita un programa o no es específica de cada **concepto**, no de la categoría completa

### Ejemplo del Problema
Dentro de una misma categoría "PROGRAMA" podrías tener:
- ✅ "Matrícula" → requiere programa
- ✅ "Inscripción" → requiere programa  
- ✅ "Material de Estudio" → requiere programa
- ❌ "Certificado de participación" → NO requiere programa (concepto futuro)

Con el campo en `PaymentCategory`, todos los conceptos de esa categoría heredarían la misma regla, limitando la flexibilidad del sistema.

## Cambios Realizados

### 1. Modelos (payment_orders/models.py)

#### PaymentCategory
```python
# ANTES
class PaymentCategory(BaseModel):
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    requires_program = models.BooleanField(default=False)  # ❌ Eliminado

# DESPUÉS
class PaymentCategory(BaseModel):
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    # Campo requires_program eliminado ✅
```

#### PaymentConcept
```python
# ANTES
class PaymentConcept(BaseModel):
    code = models.CharField(max_length=5, unique=True)
    name = models.CharField(max_length=100)
    category = models.ForeignKey('PaymentCategory', ...)
    is_active = models.BooleanField(default=True)
    description = models.TextField(blank=True)
    split_order = models.BooleanField(default=False)

# DESPUÉS
class PaymentConcept(BaseModel):
    code = models.CharField(max_length=5, unique=True)
    name = models.CharField(max_length=100)
    category = models.ForeignKey('PaymentCategory', ...)
    is_active = models.BooleanField(default=True)
    requires_program = models.BooleanField(default=False)  # ✅ Agregado
    description = models.TextField(blank=True)
    split_order = models.BooleanField(default=False)
```

### 2. Validaciones (billing/models.py)

Se actualizó la validación en `InvoiceDetail.clean()`:

```python
# ANTES
if self.payment_concept.category.requires_program and not getattr(self.invoice, 'program', None):
    raise ValidationError(...)

# DESPUÉS  
if self.payment_concept.requires_program and not getattr(self.invoice, 'program', None):
    raise ValidationError(...)
```

### 3. Fixtures

#### payment_categories.json
Se eliminó el campo `requires_program` de todas las categorías.

#### payment_concepts.json
Se agregó el campo `requires_program` a cada concepto según su lógica de negocio:

| Código | Concepto | requires_program | Justificación |
|--------|----------|------------------|---------------|
| C | Registro LC mundo | ❌ `false` | Independiente de programa |
| F | Booking Fee | ❌ `false` | Relacionado con alojamiento |
| I | Inscripción | ✅ `true` | Requiere programa académico |
| M | Matrícula | ✅ `true` | Requiere programa académico |
| E | Extensión de Matrícula | ✅ `true` | Requiere programa académico |
| P | Material de Estudio | ✅ `true` | Requiere programa académico |
| H | HomeStay | ❌ `false` | Independiente de programa |
| R | Airport Pick-up | ❌ `false` | Servicio adicional |
| D | Airport Drop-off | ❌ `false` | Servicio adicional |
| S | Seguro Médico | ❌ `false` | Independiente de programa |
| L | Custodian Letter | ❌ `false` | Servicio adicional |
| V | Student Services Fee | ❌ `false` | Servicio adicional |
| J | Servicio de Mensajería | ❌ `false` | Servicio adicional |
| Y | Homestay Special Diet | ❌ `false` | Independiente de programa |

### 4. Documentación

Se actualizó `PAYMENT_CATEGORIES_CONCEPTS.md`:
- Se eliminó la referencia a `requires_program` en `PaymentCategory`
- Se agregó la documentación del campo en `PaymentConcept`
- Se actualizó el ejemplo de código para verificar el campo

## Pasos para Aplicar los Cambios

### 1. Generar Migraciones
```bash
python manage.py makemigrations payment_orders
```

Esto generará dos operaciones:
1. `RemoveField` para eliminar `requires_program` de `PaymentCategory`
2. `AddField` para agregar `requires_program` a `PaymentConcept`

### 2. Migración de Datos

Si ya tienes datos en producción, necesitarás crear una migración de datos:

```python
# payment_orders/migrations/XXXX_migrate_requires_program_data.py
from django.db import migrations

def migrate_requires_program(apps, schema_editor):
    """
    Migra los valores de requires_program de categorías a conceptos.
    """
    PaymentCategory = apps.get_model('payment_orders', 'PaymentCategory')
    PaymentConcept = apps.get_model('payment_orders', 'PaymentConcept')
    
    # Para cada categoría que requiere programa, actualiza sus conceptos
    for category in PaymentCategory.objects.filter(requires_program=True):
        PaymentConcept.objects.filter(category=category).update(requires_program=True)

class Migration(migrations.Migration):
    dependencies = [
        ('payment_orders', 'XXXX_add_requires_program_to_concept'),
    ]
    
    operations = [
        migrations.RunPython(migrate_requires_program),
    ]
```

### 3. Aplicar Migraciones
```bash
python manage.py migrate payment_orders
```

### 4. Cargar Fixtures Actualizados
```bash
python manage.py loaddata payment_orders/fixtures/payment_categories.json
python manage.py loaddata payment_orders/fixtures/payment_concepts.json
```

## Impacto en el Sistema

### ✅ Ventajas
1. **Mayor flexibilidad**: Cada concepto puede tener su propia regla de negocio
2. **Mejor modelado**: Refleja correctamente la realidad del negocio
3. **Escalabilidad**: Facilita agregar nuevos conceptos con diferentes requisitos
4. **Código más limpio**: La validación es más directa (`concept.requires_program` vs `concept.category.requires_program`)

### ⚠️ Consideraciones
1. Los fixtures deben ser recargados para reflejar el nuevo campo
2. Si hay código en otros proyectos que usan `category.requires_program`, debe actualizarse
3. Pruebas unitarias que validen este comportamiento deben actualizarse

## Verificación Post-Migración

```python
# Verificar que los conceptos tienen el campo correcto
from payment_orders.models import PaymentConcept

# Conceptos que DEBEN requerir programa
program_concepts = PaymentConcept.objects.filter(code__in=['I', 'M', 'E', 'P'])
assert all(c.requires_program for c in program_concepts), "Los conceptos de programa deben requerir programa"

# Conceptos que NO deben requerir programa
independent_concepts = PaymentConcept.objects.filter(code__in=['C', 'F', 'H', 'R', 'D', 'S', 'L', 'V', 'J', 'Y'])
assert not any(c.requires_program for c in independent_concepts), "Los conceptos independientes no deben requerir programa"

print("✅ Migración verificada correctamente")
```

## Consultas Actualizadas

### Obtener conceptos que requieren programa
```python
# ANTES
concepts = PaymentConcept.objects.filter(category__requires_program=True)

# DESPUÉS
concepts = PaymentConcept.objects.filter(requires_program=True)
```

### Validar si un concepto requiere programa
```python
# ANTES
if payment_concept.category.requires_program:
    # validar programa
    
# DESPUÉS
if payment_concept.requires_program:
    # validar programa
```

## Fecha de Implementación
**2026-01-19**

## Responsable
GitHub Copilot / Equipo de Desarrollo

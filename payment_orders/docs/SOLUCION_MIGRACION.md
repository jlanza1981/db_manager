# 🔧 Solución al Error de Migración

## Problema

Django dice:
```
It is impossible to add a non-nullable field 'concept' to paymentorderdetails 
without specifying a default.
```

## ¿Por qué ocurre?

Aunque creas que todo es nuevo, Django detectó que la tabla `payment_order_details` **ya existe** en la base de datos (de migraciones anteriores).

---

## 🎯 Soluciones (Elige una)

### ✅ Opción 1: Permitir NULL temporalmente (RECOMENDADA)

El campo `concept` ya está como `null=True, blank=True` en el modelo, lo cual está **correcto**.

**Cuando Django pregunte, selecciona:**
```
Opción 2) Quit and manually define a default value in models.py
```

**Luego presiona Ctrl+C y ejecuta:**

```bash
# Eliminar la migración parcial que se creó
Remove-Item payment_orders/migrations/0*_auto_*.py

# Crear la migración nuevamente
python manage.py makemigrations payment_orders
```

Esta vez Django debería aceptar que el campo es nullable.

---

### ✅ Opción 2: Proporcionar un default temporal (SI YA PRESIONASTE 1)

Si ya seleccionaste la opción 1 en el prompt, Django te pedirá un valor default.

**Escribe:**
```python
None
```

Esto establecerá `None` como valor por defecto para registros existentes.

Luego ejecuta:
```bash
python manage.py migrate payment_orders
```

---

### ✅ Opción 3: Borrar datos existentes y empezar desde cero (SI NO IMPORTA PERDER DATOS)

Si estás seguro de que no hay datos importantes:

```bash
# Opción 3a: Eliminar TODA la base de datos
Remove-Item db.sqlite3
python manage.py migrate

# O Opción 3b: Eliminar solo la tabla payment_order_details
python manage.py dbshell
```

Luego en el shell SQL:
```sql
DROP TABLE IF EXISTS payment_order_details;
DROP TABLE IF EXISTS payment_order;
.exit
```

Después:
```bash
python manage.py migrate payment_orders
```

---

### ✅ Opción 4: Migración en dos pasos (MÁS SEGURA)

#### Paso 1: Crear migración solo para los nuevos modelos

```bash
python manage.py makemigrations payment_orders
```

Si pregunta, selecciona opción **2 (Quit)** y presiona Ctrl+C.

#### Paso 2: Crear una migración de datos para poblar concepts

```bash
python manage.py makemigrations payment_orders --empty --name populate_existing_concepts
```

Edita el archivo de migración creado:

```python
from django.db import migrations

def populate_concepts(apps, schema_editor):
    """
    Pobla el campo concept en PaymentOrderDetails existentes
    basándose en el payment_type
    """
    PaymentOrderDetails = apps.get_model('payment_orders', 'PaymentOrderDetails')
    PaymentType = apps.get_model('payment_orders', 'PaymentType')
    
    for detail in PaymentOrderDetails.objects.all():
        # Si el tipo tiene conceptos asociados, tomar el primero
        concepts = detail.payment_type.concepts.all()
        if concepts.exists():
            detail.concept = concepts.first()
            detail.save()

class Migration(migrations.Migration):
    dependencies = [
        ('payment_orders', 'XXXX_anterior'),  # Número de la migración anterior
    ]

    operations = [
        migrations.RunPython(populate_concepts, migrations.RunPython.noop),
    ]
```

#### Paso 3: Aplicar ambas migraciones

```bash
python manage.py migrate payment_orders
```

---

## 🚀 Solución Rápida (LO MÁS SIMPLE)

**Si acabas de empezar y NO hay datos importantes:**

```powershell
# 1. Verificar si hay datos
python manage.py shell
```

```python
from payment_orders.models import PaymentOrderDetails
print(f"Registros existentes: {PaymentOrderDetails.objects.count()}")
exit()
```

**Si hay 0 registros o no importa perderlos:**

```powershell
# 2. Eliminar migraciones de payment_orders (excepto __init__.py)
Get-ChildItem payment_orders/migrations/*.py | Where-Object { $_.Name -ne "__init__.py" } | Remove-Item

# 3. Eliminar tablas relacionadas
python manage.py dbshell
```

```sql
DROP TABLE IF EXISTS payment_type_concept_mapping;
DROP TABLE IF EXISTS payment_order_details;
DROP TABLE IF EXISTS payment_order_program;
DROP TABLE IF EXISTS payment_order;
DROP TABLE IF EXISTS payment_concept;
DROP TABLE IF EXISTS payment_type;
DROP TABLE IF EXISTS payment_category;
.exit
```

```powershell
# 4. Crear migraciones desde cero
python manage.py makemigrations payment_orders

# 5. Aplicar migraciones
python manage.py migrate payment_orders

# 6. Cargar fixtures
python payment_orders/load_payment_fixtures.py
```

---

## ❓ ¿Qué hacer AHORA MISMO?

### Si estás en el prompt de Django:

**Opción 1:** Selecciona `2` (Quit), presiona Ctrl+C, y sigue "Opción 1" arriba.

**Opción 2:** Selecciona `1` (Provide default), escribe `None`, y continúa.

---

## 🔍 Verificar Estado Actual

```bash
# Ver migraciones aplicadas
python manage.py showmigrations payment_orders

# Ver tablas en la base de datos
python manage.py dbshell
```

```sql
.tables
.schema payment_order_details
.exit
```

---

## 📝 Nota Importante

El campo `concept` ya está definido correctamente como `null=True, blank=True` en el modelo:

```python
concept = models.ForeignKey(
    'PaymentConcept',
    on_delete=models.PROTECT,
    null=True,        # ← Permite NULL ✓
    blank=True,       # ← Permite vacío en forms ✓
    related_name='order_details',
    verbose_name=_('Concepto')
)
```

**Esto significa que los registros antiguos pueden tener `concept=None`, lo cual es válido.**

Los nuevos registros creados con `create_from_payment_type()` SÍ tendrán el concepto asignado automáticamente.

---

## ✅ Recomendación Final

**Si no hay datos importantes:**
- Usa la **Solución Rápida** (eliminar todo y empezar desde cero)

**Si hay datos importantes:**
- Usa la **Opción 4** (Migración en dos pasos con script de población)

**Si solo quieres que funcione ya:**
- Selecciona opción `1`, escribe `None`, y continúa con la migración


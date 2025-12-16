# Diagrama Visual: Arquitectura Híbrida de Pagos

## Flujo Completo del Sistema

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                          CAPA DE PRESENTACIÓN                               │
│                         (Lo que ve el usuario)                              │
└─────────────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────────────────┐
│  Formulario de Orden de Pago                                                 │
│                                                                               │
│  Seleccione tipo de pago:                                                    │
│                                                                               │
│  📦 PAQUETES (Tipos Combinados)                                              │
│  ┌────────────────────────────────────────────────────────────┐             │
│  │ ☐ Inscripción y Matrícula (B)             $2,000  ⭐Popular│             │
│  │ ☐ Inscripción + Matrícula + Booking (BF)  $3,000  💰Ahorra│             │
│  │ ☐ Inscripción + Booking Fee (IF)          $1,500          │             │
│  └────────────────────────────────────────────────────────────┘             │
│                                                                               │
│  📄 INDIVIDUALES                                                             │
│  ┌────────────────────────────────────────────────────────────┐             │
│  │ ☐ Inscripción (I)                         $1,000          │             │
│  │ ☐ Matrícula (M)                           $1,000          │             │
│  │ ☐ Booking Fee (F)                         $500            │             │
│  └────────────────────────────────────────────────────────────┘             │
│                                                                               │
│  [💡 Tip: Los paquetes incluyen descuento automático]                       │
└──────────────────────────────────────────────────────────────────────────────┘
                                     │
                                     │ Usuario selecciona "B"
                                     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                          CAPA DE LÓGICA                                     │
│                    (PaymentOrderDetails.create_from_payment_type)           │
└─────────────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────────────────┐
│  payment_type = PaymentType.objects.get(code='B')                            │
│                                                                               │
│  if payment_type.is_combined:  # True                                        │
│      concepts = payment_type.get_concepts()  # [I, M]                        │
│      for concept in concepts:                                                │
│          create_detail(concept, amount/count)  # Divide automáticamente      │
└──────────────────────────────────────────────────────────────────────────────┘
                                     │
                                     │ Descomposición automática
                                     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                          CAPA DE DATOS                                      │
│                         (Base de Datos)                                     │
└─────────────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────────────────┐
│  Tabla: payment_order_details                                                │
│                                                                               │
│  ┌────┬──────────────┬───────────┬────────┬──────────┬──────────┐           │
│  │ ID │ payment_type │ concept   │ amount │ discount │ sub_total│           │
│  ├────┼──────────────┼───────────┼────────┼──────────┼──────────┤           │
│  │ 1  │ B            │ I (Inscr.)│ $1,000 │   10%    │  $900    │  ✓        │
│  ├────┼──────────────┼───────────┼────────┼──────────┼──────────┤           │
│  │ 2  │ B            │ M (Matríc)│ $1,000 │   10%    │  $900    │  ✓        │
│  └────┴──────────────┴───────────┴────────┴──────────┴──────────┘           │
│                                                                               │
│  💾 Resultado: 2 registros granulares desde 1 selección del usuario         │
└──────────────────────────────────────────────────────────────────────────────┘
```

---

## Estructura de Modelos

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                         MODELO DE DATOS                                      │
└──────────────────────────────────────────────────────────────────────────────┘

     ┌─────────────────────┐
     │  PaymentCategory    │  Categorías de clasificación
     │─────────────────────│
     │ • code              │  Ej: PROGRAM, ACCOMMODATION
     │ • name              │  
     │ • requires_program  │  Boolean: ¿Necesita programa?
     └──────────┬──────────┘
                │ 1:N
                │
     ┌──────────▼──────────┐
     │  PaymentConcept     │  Conceptos atómicos (unidades básicas)
     │─────────────────────│
     │ • code              │  Ej: I, M, F
     │ • name              │  Ej: Inscripción, Matrícula
     │ • category_id       │  FK → PaymentCategory
     └──────────┬──────────┘
                │ N:M (through)
                │
     ┌──────────▼──────────┐
     │  PaymentType        │  Tipos de pago (simples o combinados)
     │─────────────────────│
     │ • code              │  Ej: B, BF, M
     │ • description       │  
     │ • is_combined       │  Boolean: ¿Es paquete?
     │ • category_id       │  FK → PaymentCategory
     └──────────┬──────────┘
                │
                │ Through Table
                │
     ┌──────────▼─────────────────────────┐
     │  PaymentTypeConceptMapping         │  Mapeo N:M
     │────────────────────────────────────│
     │ • payment_type_id                  │  Qué conceptos incluye
     │ • concept_id                       │  cada tipo de pago
     │ • order                            │  Orden de aplicación
     └────────────────────────────────────┘


     ┌─────────────────────┐
     │  PaymentOrder       │  Orden de pago
     │─────────────────────│
     │ • order_number      │
     │ • student_id        │
     │ • total_order       │
     └──────────┬──────────┘
                │ 1:N
                │
     ┌──────────▼──────────┐
     │ PaymentOrderDetails │  Detalles facturados (granular)
     │─────────────────────│
     │ • payment_order_id  │  FK → PaymentOrder
     │ • payment_type_id   │  FK → PaymentType (lo que eligió)
     │ • concept_id        │  FK → PaymentConcept (lo que se factura)
     │ • amount            │  
     │ • discount_amount   │
     │ • sub_total         │  
     └─────────────────────┘
```

---

## Ejemplo Visual: Tipo Combinado "BF"

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  TIPO DE PAGO: BF (Inscripción + Matrícula + Booking Fee)                   │
└──────────────────────────────────────────────────────────────────────────────┘

    PaymentType (BF)
    ├─ code: "BF"
    ├─ description: "Inscripción, Matrícula y Booking Fee"
    ├─ is_combined: True ✓
    ├─ category: PROGRAM
    └─ concepts: (a través de PaymentTypeConceptMapping)
         │
         ├─ [1] PaymentConcept (I)
         │      ├─ code: "I"
         │      ├─ name: "Inscripción"
         │      └─ category: PROGRAM (requires_program=True)
         │
         ├─ [2] PaymentConcept (M)
         │      ├─ code: "M"
         │      ├─ name: "Matrícula"
         │      └─ category: PROGRAM (requires_program=True)
         │
         └─ [3] PaymentConcept (F)
                ├─ code: "F"
                ├─ name: "Booking Fee"
                └─ category: ACCOMMODATION (requires_program=False)


┌──────────────────────────────────────────────────────────────────────────────┐
│  CUANDO UN USUARIO SELECCIONA "BF":                                          │
└──────────────────────────────────────────────────────────────────────────────┘

Input del usuario:
  ┌─────────────────────────────────────────┐
  │ Tipo: BF                                │
  │ Monto: $3,000                           │
  │ Descuento: 10%                          │
  └─────────────────────────────────────────┘
                  │
                  │ create_from_payment_type()
                  ▼
Output en la Base de Datos:
  ┌─────────────────────────────────────────┐
  │ PaymentOrderDetails #1                  │
  │ ├─ payment_type: BF                     │
  │ ├─ concept: I (Inscripción)             │
  │ ├─ amount: $1,000                       │
  │ ├─ discount: 10%                        │
  │ └─ sub_total: $900                      │
  └─────────────────────────────────────────┘
  ┌─────────────────────────────────────────┐
  │ PaymentOrderDetails #2                  │
  │ ├─ payment_type: BF                     │
  │ ├─ concept: M (Matrícula)               │
  │ ├─ amount: $1,000                       │
  │ ├─ discount: 10%                        │
  │ └─ sub_total: $900                      │
  └─────────────────────────────────────────┘
  ┌─────────────────────────────────────────┐
  │ PaymentOrderDetails #3                  │
  │ ├─ payment_type: BF                     │
  │ ├─ concept: F (Booking Fee)             │
  │ ├─ amount: $1,000                       │
  │ ├─ discount: 10%                        │
  │ └─ sub_total: $900                      │
  └─────────────────────────────────────────┘

Total Orden: $2,700
```

---

## Flujo de Reportes

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  MISMOS DATOS, MÚLTIPLES VISTAS                                              │
└──────────────────────────────────────────────────────────────────────────────┘


Vista 1: FACTURA PARA CLIENTE
────────────────────────────────
SELECT 
  payment_type.description,
  SUM(sub_total)
FROM payment_order_details
GROUP BY payment_type_id

Resultado:
┌──────────────────────────────────────┬──────────┐
│ Descripción                          │ Total    │
├──────────────────────────────────────┼──────────┤
│ Inscripción, Matrícula y Booking Fee │ $2,700   │
└──────────────────────────────────────┴──────────┘


Vista 2: CONTABILIDAD (Conceptos)
──────────────────────────────────
SELECT 
  concept.name,
  SUM(sub_total)
FROM payment_order_details
GROUP BY concept_id

Resultado:
┌──────────────────┬──────────┐
│ Concepto         │ Total    │
├──────────────────┼──────────┤
│ Inscripción      │ $900     │
│ Matrícula        │ $900     │
│ Booking Fee      │ $900     │
└──────────────────┴──────────┘


Vista 3: ANÁLISIS ESTRATÉGICO (Categorías)
───────────────────────────────────────────
SELECT 
  category.name,
  SUM(sub_total)
FROM payment_order_details
JOIN concept ON concept_id
JOIN category ON concept.category_id
GROUP BY category_id

Resultado:
┌──────────────────────────┬──────────┐
│ Categoría                │ Total    │
├──────────────────────────┼──────────┤
│ Dependiente de Programa  │ $1,800   │
│ Alojamiento              │ $900     │
└──────────────────────────┴──────────┘


Vista 4: MARKETING (Paquetes más vendidos)
───────────────────────────────────────────
SELECT 
  payment_type.description,
  COUNT(DISTINCT payment_order_id) as ventas
FROM payment_order_details
WHERE payment_type.is_combined = True
GROUP BY payment_type_id
ORDER BY ventas DESC

Resultado:
┌──────────────────────────────────────┬────────┐
│ Paquete                              │ Ventas │
├──────────────────────────────────────┼────────┤
│ Inscripción, Matrícula y Booking Fee │ 145    │
│ Inscripción y Matrícula              │ 89     │
│ Inscripción y Booking Fee            │ 34     │
└──────────────────────────────────────┴────────┘
```

---

## Comparación Visual: Con vs Sin Descomposición

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  ❌ SIN DESCOMPOSICIÓN (Enfoque Malo)                                       │
└──────────────────────────────────────────────────────────────────────────────┘

payment_order_details:
┌────┬──────────────┬──────────┬──────────┐
│ ID │ payment_type │ amount   │ concept  │
├────┼──────────────┼──────────┼──────────┤
│ 1  │ BF           │ $3,000   │ NULL     │  ← ¿Cuánto es de cada concepto? 🤷
└────┴──────────────┴──────────┴──────────┘

Problemas:
  ❌ No sabes cuánto es de Inscripción, Matrícula o Booking Fee
  ❌ Reportes por concepto: IMPOSIBLES
  ❌ Descuentos selectivos: IMPOSIBLES
  ❌ Contabilidad detallada: COMPLEJA
  ❌ Auditoría granular: NO EXISTE


┌──────────────────────────────────────────────────────────────────────────────┐
│  ✅ CON DESCOMPOSICIÓN (Enfoque Óptimo)                                     │
└──────────────────────────────────────────────────────────────────────────────┘

payment_order_details:
┌────┬──────────────┬──────────────┬──────────┬──────────┐
│ ID │ payment_type │ concept      │ amount   │ sub_total│
├────┼──────────────┼──────────────┼──────────┼──────────┤
│ 1  │ BF           │ I (Inscr.)   │ $1,000   │ $900     │  ← Claro ✓
│ 2  │ BF           │ M (Matríc.)  │ $1,000   │ $900     │  ← Claro ✓
│ 3  │ BF           │ F (Booking)  │ $1,000   │ $900     │  ← Claro ✓
└────┴──────────────┴──────────────┴──────────┴──────────┘

Ventajas:
  ✅ Totales exactos por concepto
  ✅ Reportes flexibles (concepto, tipo, categoría)
  ✅ Descuentos proporcionales automáticos
  ✅ Contabilidad precisa
  ✅ Auditoría completa
  ✅ Facturación detallada
  ✅ Trazabilidad: sabes que vino del paquete "BF"
```

---

## Decisión de Arquitectura

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                    ¿QUÉ ENFOQUE ELEGIR?                                      │
└──────────────────────────────────────────────────────────────────────────────┘

                        ┌─────────────────┐
                        │   HÍBRIDO ✅    │
                        │ (Implementado)  │
                        └────────┬────────┘
                                 │
                    ┌────────────┴────────────┐
                    │                         │
          ┌─────────▼─────────┐     ┌────────▼────────┐
          │  Usuario ve:      │     │  Sistema guarda:│
          │  Tipos Combinados │     │  Conceptos      │
          │  (Paquetes)       │     │  Individuales   │
          └───────────────────┘     └─────────────────┘
                    │                         │
                    │                         │
          ┌─────────▼─────────┐     ┌────────▼────────┐
          │ ✓ UX Simple       │     │ ✓ Datos Granular│
          │ ✓ 1 Clic          │     │ ✓ Reportes      │
          │ ✓ Paquetes        │     │ ✓ Contabilidad  │
          │ ✓ Descuentos      │     │ ✓ Auditoría     │
          └───────────────────┘     └─────────────────┘


Alternativas descartadas:

❌ Solo Tipos Combinados (sin descomponer)
   Problema: Pérdida de granularidad, reportes imposibles

❌ Solo Registros Individuales (sin paquetes)
   Problema: UX pobre, muchos clics, errores humanos

✅ Híbrido (Lo mejor de ambos mundos)
   Solución: Automáticamente descompone combinados en individuales
```

---

## Código Clave

```python
# 🔑 MÉTODO MÁGICO que hace toda la descomposición automática

@staticmethod
def create_from_payment_type(payment_order, payment_type, amount, **kwargs):
    """
    Crea detalles automáticamente:
    - Si es simple: 1 detalle
    - Si es combinado: N detalles (uno por concepto)
    """
    details = []
    
    if payment_type.is_combined:
        # Dividir entre conceptos
        concepts = payment_type.get_concepts()
        amount_per_concept = amount / concepts.count()
        
        for concept in concepts:
            detail = PaymentOrderDetails(
                payment_type=payment_type,  # Guarda origen (B, BF, etc.)
                concept=concept,            # Guarda concepto (I, M, F)
                amount=amount_per_concept,
                **kwargs
            )
            detail.save()
            details.append(detail)
    else:
        # Crear uno solo
        concept = payment_type.get_concepts().first()
        detail = PaymentOrderDetails(
            payment_type=payment_type,
            concept=concept,
            amount=amount,
            **kwargs
        )
        detail.save()
        details.append(detail)
    
    return details
```

---

## Resumen Final

```
╔══════════════════════════════════════════════════════════════════════════════╗
║                           DECISIÓN FINAL                                     ║
╚══════════════════════════════════════════════════════════════════════════════╝

Pregunta: ¿Tipos combinados o registros individuales?

Respuesta: AMBOS - Enfoque Híbrido ✅

┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                               │
│  • Usuario selecciona TIPOS COMBINADOS (paquetes, simplicidad)              │
│                                                                               │
│  • Sistema guarda REGISTROS INDIVIDUALES (conceptos, granularidad)          │
│                                                                               │
│  • Método create_from_payment_type() hace la traducción automática          │
│                                                                               │
│  • Resultado: UX simple + Datos precisos = Sistema óptimo                   │
│                                                                               │
└──────────────────────────────────────────────────────────────────────────────┘

Implementación:
  ✓ PaymentCategory: Clasificar por tipo (programa, alojamiento, servicios)
  ✓ PaymentConcept: Conceptos atómicos facturables
  ✓ PaymentType: Tipos simples y combinados (paquetes)
  ✓ PaymentOrderDetails: Registros granulares con payment_type + concept
  ✓ create_from_payment_type(): Descomposición automática

Beneficios:
  ✓ Simplicidad para usuarios
  ✓ Precisión para contabilidad
  ✓ Flexibilidad para reportes
  ✓ Trazabilidad completa
  ✓ Escalabilidad del sistema
╚══════════════════════════════════════════════════════════════════════════════╝
```


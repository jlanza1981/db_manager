#!/usr/bin/.env python
"""
Script para cargar automáticamente todos los fixtures del sistema de pagos
en el orden correcto.

Uso:
    python payment_orders/load_payment_fixtures.py

O desde manage.py shell:
    python manage.py shell < payment_orders/load_payment_fixtures.py
"""

import os
import sys
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'db_manager.settings')
django.setup()

from django.core.management import call_command
from django.db import connection
from payment_orders.models import (
    PaymentCategory,
    PaymentConcept,
)


def check_tables_exist():
    """Verifica que las tablas necesarias existan en la base de datos"""
    tables = connection.introspection.table_names()
    required_tables = [
        'payment_category',
        'payment_concept',
        'payment_type',
        'payment_type_concept_mapping'
    ]

    missing_tables = [table for table in required_tables if table not in tables]

    if missing_tables:
        print("❌ ERROR: Faltan las siguientes tablas en la base de datos:")
        for table in missing_tables:
            print(f"   - {table}")
        print("\n💡 Ejecuta primero: python manage.py migrate")
        return False

    return True


def show_current_state():
    """Muestra el estado actual de los datos"""
    print("\n📊 Estado actual de la base de datos:")
    print(f"   - PaymentCategory: {PaymentCategory.objects.count()} registros")
    print(f"   - PaymentConcept: {PaymentConcept.objects.count()} registros")


def load_fixtures():
    """Carga todos los fixtures en el orden correcto"""

    print("=" * 80)
    print("🚀 CARGA DE FIXTURES DEL SISTEMA DE PAGOS")
    print("=" * 80)

    # Verificar que las tablas existan
    if not check_tables_exist():
        return False

    # Mostrar estado inicial
    show_current_state()

    # Lista de fixtures en orden
    fixtures = [
        ('payment_categories.json', 'Categorías de Pago'),
        ('payment_concepts.json', 'Conceptos de Pago'),
        ('estrtuctura_pagos.json', 'Categorías de Pago'),
        ('estrtuctura_campos_pagos.json', 'Conceptos de Pago'),

    ]

    print("\n" + "=" * 80)
    print("📦 Cargando fixtures...")
    print("=" * 80)

    for fixture_file, description in fixtures:
        fixture_path = f'payment_orders/fixtures/{fixture_file}'

        try:
            print(f"\n⏳ Cargando {description}...")
            print(f"   Archivo: {fixture_file}")

            call_command('loaddata', fixture_path, verbosity=1)

            print(f"   ✅ {description} cargado correctamente")

        except Exception as e:
            print(f"   ❌ Error cargando {description}: {str(e)}")
            return False

    # Mostrar estado final
    print("\n" + "=" * 80)
    print("✅ FIXTURES CARGADOS EXITOSAMENTE")
    print("=" * 80)

    show_current_state()

    # Verificar tipos combinados
    print("\n" + "=" * 80)
    print("🔍 Verificación de Tipos Combinados:")
    print("=" * 80)


    # Verificar categorías
    print("\n" + "=" * 80)
    print("📋 Resumen por Categoría:")
    print("=" * 80)

    for category in PaymentCategory.objects.all():
        concepts_count = category.concepts.count()
        types_count = category.payment_types.count()
        req = "Sí" if category.requires_program else "No"

        print(f"\n   {category.name} ({category.code})")
        print(f"   ├─ Requiere programa: {req}")
        print(f"   ├─ Conceptos: {concepts_count}")
        print(f"   └─ Tipos de pago: {types_count}")

    print("\n" + "=" * 80)
    print("🎉 ¡Proceso completado exitosamente!")
    print("=" * 80)
    print("\n💡 Siguiente paso: Usa PaymentOrderDetails.create_from_payment_type()")
    print("   para crear detalles de órdenes con descomposición automática.\n")

    return True


if __name__ == '__main__':
    try:
        success = load_fixtures()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Proceso interrumpido por el usuario")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Error inesperado: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


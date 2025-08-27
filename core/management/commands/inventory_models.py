import csv
from collections import defaultdict
from django.core.management.base import BaseCommand
from django.apps import apps
from django.db import connection

# Heurística de clasificación por prefijos / substrings en el nombre del modelo o tabla
SUGGESTION_RULES = [
    ("crm", "crm"),
    ("afldo", "affiliates"),
    ("banner", "marketing"),
    ("marketing", "marketing"),
    ("webinar", "marketing"),
    ("survey", "surveys"),
    ("question", "surveys"),
    ("favorite", "favorites"),
    ("payment", "finance"),
    ("quotation", "finance"),
    ("quote", "finance"),
    ("immov", "housing"),
    ("furniture", "housing"),
    ("employmentopportunity", "careers"),
    ("studywork", "careers"),
    ("userprofiler", "profiling"),
    ("institution", "institutions"),
    ("headquarters", "institutions"),
    ("office", "institutions"),
    ("countries", "geography"),
    ("continent", "geography"),
    ("cities", "geography"),
    ("course", "courses"),
    ("intensity", "courses"),
    ("range", "courses"),
    ("seasonprice", "courses"),
    ("HostingPaymentPlan", "housing"),
    ("token", "core"),
    ("resetpassword", "core"),
    ("typesuser", "core"),
    ("system", "core"),
]

EXCLUDE_APPS = {"admin", "auth", "contenttypes", "sessions", "messages", "staticfiles"}
LEGACY_APP = "infrastructure"

class Command(BaseCommand):
    help = "Genera un CSV con inventario de modelos y sugerencia de nueva app (bounded context)."

    def add_arguments(self, parser):
        parser.add_argument("--csv", dest="csv_path", default="model_inventory.csv", help="Ruta de salida CSV")
        parser.add_argument("--counts", action="store_true", help="Incluir conteo de filas (puede ser lento)")

    def handle(self, *args, **options):
        csv_path = options["csv_path"]
        include_counts = options["counts"]

        rows = []
        for model in apps.get_models():
            app_label = model._meta.app_label
            if app_label in EXCLUDE_APPS:
                continue
            name = model.__name__
            db_table = model._meta.db_table
            file_path = getattr(model, "__module__", "")
            # Sugerencia
            suggestion = self.suggest_app(name.lower(), db_table.lower()) if app_label == LEGACY_APP else app_label
            # Dependencias FK
            fk_deps = []
            m2m_deps = []
            for field in model._meta.get_fields():
                if field.is_relation and field.many_to_one and field.remote_field:
                    fk_deps.append(f"{field.related_model._meta.app_label}.{field.related_model.__name__}")
                if field.is_relation and field.many_to_many and field.remote_field:
                    m2m_deps.append(f"{field.related_model._meta.app_label}.{field.related_model.__name__}")
            fk_deps = sorted(set(fk_deps))
            m2m_deps = sorted(set(m2m_deps))
            row_count = None
            if include_counts:
                with connection.cursor() as cur:
                    try:
                        cur.execute(f'SELECT COUNT(*) FROM "{db_table}"')
                        row_count = cur.fetchone()[0]
                    except Exception:  # pragma: no cover - tabla inexistente u otro error
                        row_count = 'ERR'
            risk_level = self.compute_risk(len(fk_deps) + len(m2m_deps))
            rows.append({
                'model_full_name': f"{app_label}.{name}",
                'class_name': name,
                'legacy_app': app_label,
                'db_table': db_table,
                'file_module': file_path,
                'fk_dependencies': ";".join(fk_deps),
                'm2m_dependencies': ";".join(m2m_deps),
                'row_count': row_count if row_count is not None else '',
                'suggested_new_app': suggestion,
                'risk_level': risk_level,
            })

        fieldnames = list(rows[0].keys()) if rows else []
        with open(csv_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

        grouped = defaultdict(int)
        for r in rows:
            grouped[r['suggested_new_app']] += 1

        self.stdout.write(self.style.SUCCESS(f"Inventario generado en {csv_path}"))
        for app, count in sorted(grouped.items(), key=lambda x: x[0]):
            self.stdout.write(f"  {app}: {count} modelos")

    def suggest_app(self, name: str, table: str) -> str:
        target = name + "_" + table
        for needle, suggested in SUGGESTION_RULES:
            if needle in target:
                return suggested
        return 'core'  # fallback genérico

    def compute_risk(self, dep_count: int) -> str:
        if dep_count >= 15:
            return 'alta'
        if dep_count >= 5:
            return 'media'
        return 'baja'


"""Validate the empirical inputs required by the RESS manuscript.

The script never generates, imputes or alters observations. It fails on empty
templates, example rows and synthetic identifiers by design.
"""

from __future__ import annotations

import csv
import math
import sys
from collections import Counter, defaultdict
from datetime import date, datetime
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent

SCHEMAS = {
    "equipment-registry.csv": [
        "equipment_id",
        "production_line",
        "equipment_class",
        "criticality",
        "analysis_role",
        "inclusion_reason",
        "exclusion_reason",
        "source_system",
        "source_record_id",
        "extracted_at",
    ],
    "equipment-monthly.csv": [
        "equipment_id",
        "observation_month",
        "scheduled_hours",
        "uptime_hours",
        "downtime_hours",
        "failure_events",
        "mtbf_hours",
        "mttr_hours",
        "availability",
        "source_system",
        "source_record_id",
        "extracted_at",
    ],
    "phase-calendar.csv": [
        "phase_id",
        "phase_label",
        "period_start",
        "period_end",
        "barrier_activated",
        "active_barriers",
        "source_document",
        "notes",
    ],
    "barrier-demands.csv": [
        "demand_id",
        "barrier_id",
        "demand_date",
        "equipment_id",
        "production_line",
        "demand_type",
        "barrier_success",
        "source_system",
        "source_record_id",
        "notes",
    ],
    "service-orders.csv": [
        "work_order_id",
        "equipment_id",
        "production_line",
        "opened_at",
        "closed_at",
        "maintenance_type",
        "planned_flag",
        "unplanned_downtime_flag",
        "downtime_start",
        "downtime_end",
        "downtime_hours",
        "labor_hours",
        "parts_cost_brl",
        "source_system",
        "source_record_id",
    ],
    "financial-records.csv": [
        "financial_record_id",
        "record_date",
        "record_type",
        "category",
        "barrier_id",
        "amount_brl",
        "realised_or_estimated",
        "source_document",
        "source_record_id",
        "notes",
    ],
}

FORBIDDEN_MARKERS = ("SYNTHETIC", "SYN_", "EXAMPLE", "EXEMPLO", "DELETE", "999")


def load_csv(filename: str, errors: list[str]) -> list[dict[str, str]]:
    path = BASE_DIR / filename
    if not path.exists():
        errors.append(f"{filename}: arquivo ausente")
        return []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        headers = list(reader.fieldnames or [])
        if headers != SCHEMAS[filename]:
            errors.append(
                f"{filename}: cabeçalho incorreto; esperado {SCHEMAS[filename]}, recebido {headers}"
            )
        rows = list(reader)
    if not rows:
        errors.append(f"{filename}: template vazio; fornecer dados empíricos")
    for row_number, row in enumerate(rows, start=2):
        joined = "|".join(str(value).upper() for value in row.values())
        if any(marker in joined for marker in FORBIDDEN_MARKERS):
            errors.append(f"{filename}:{row_number}: marcador sintético/de exemplo proibido")
    return rows


def parse_float(value: str, field: str, location: str, errors: list[str]) -> float | None:
    try:
        parsed = float(value.replace(",", "."))
    except (AttributeError, ValueError):
        errors.append(f"{location}: {field} não numérico: {value!r}")
        return None
    if not math.isfinite(parsed):
        errors.append(f"{location}: {field} não finito")
        return None
    return parsed


def parse_date(value: str, field: str, location: str, errors: list[str]) -> date | None:
    try:
        return date.fromisoformat(value)
    except ValueError:
        errors.append(f"{location}: {field} deve usar YYYY-MM-DD: {value!r}")
        return None


def parse_datetime(value: str, field: str, location: str, errors: list[str]) -> datetime | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        errors.append(f"{location}: {field} deve usar ISO 8601: {value!r}")
        return None


def unique(rows: list[dict[str, str]], field: str, filename: str, errors: list[str]) -> None:
    values = [row.get(field, "") for row in rows]
    blanks = sum(not value for value in values)
    if blanks:
        errors.append(f"{filename}: {blanks} valores vazios em {field}")
    duplicates = [value for value, count in Counter(values).items() if value and count > 1]
    if duplicates:
        errors.append(f"{filename}: {field} duplicado: {duplicates[:5]}")


def validate_registry(rows: list[dict[str, str]], errors: list[str], warnings: list[str]) -> set[str]:
    if not rows:
        return set()
    unique(rows, "equipment_id", "equipment-registry.csv", errors)
    valid_roles = {"primary", "holdout", "excluded"}
    for line_number, row in enumerate(rows, start=2):
        role = row["analysis_role"].strip().lower()
        if role not in valid_roles:
            errors.append(f"equipment-registry.csv:{line_number}: analysis_role inválido")
        if not row["source_system"] or not row["source_record_id"]:
            errors.append(f"equipment-registry.csv:{line_number}: origem não rastreável")
        if role == "excluded" and not row["exclusion_reason"].strip():
            errors.append(f"equipment-registry.csv:{line_number}: exclusão sem motivo")
    role_counts = Counter(row["analysis_role"].strip().lower() for row in rows)
    if len(rows) != 23:
        warnings.append(f"Cadastro contém {len(rows)} equipamentos; o artigo afirma 23 e deve ser atualizado")
    if role_counts["primary"] != 16:
        warnings.append(
            f"Coorte primary contém {role_counts['primary']} equipamentos; o artigo afirma 16 e deve ser atualizado"
        )
    return {row["equipment_id"] for row in rows}


def validate_panel(
    rows: list[dict[str, str]],
    registry_ids: set[str],
    primary_ids: set[str],
    errors: list[str],
    warnings: list[str],
) -> None:
    if not rows:
        return
    seen: set[tuple[str, str]] = set()
    months_by_equipment: dict[str, set[str]] = defaultdict(set)
    for line_number, row in enumerate(rows, start=2):
        location = f"equipment-monthly.csv:{line_number}"
        equipment_id = row["equipment_id"]
        month = row["observation_month"]
        key = (equipment_id, month)
        if key in seen:
            errors.append(f"{location}: chave equipamento-mês duplicada {key}")
        seen.add(key)
        months_by_equipment[equipment_id].add(month)
        if registry_ids and equipment_id not in registry_ids:
            errors.append(f"{location}: equipamento ausente no cadastro")
        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            errors.append(f"{location}: observation_month deve usar YYYY-MM")

        scheduled = parse_float(row["scheduled_hours"], "scheduled_hours", location, errors)
        uptime = parse_float(row["uptime_hours"], "uptime_hours", location, errors)
        downtime = parse_float(row["downtime_hours"], "downtime_hours", location, errors)
        failures = parse_float(row["failure_events"], "failure_events", location, errors)
        availability = parse_float(row["availability"], "availability", location, errors)
        if None not in (scheduled, uptime, downtime):
            assert scheduled is not None and uptime is not None and downtime is not None
            if min(scheduled, uptime, downtime) < 0:
                errors.append(f"{location}: horas negativas")
            if abs(scheduled - uptime - downtime) > max(0.02, 0.0001 * scheduled):
                errors.append(f"{location}: scheduled_hours não fecha com uptime+downtime")
        if availability is not None:
            if not 0 < availability < 1:
                errors.append(f"{location}: availability deve estar entre zero e um")
            if uptime is not None and downtime is not None and uptime + downtime > 0:
                expected = uptime / (uptime + downtime)
                if abs(availability - expected) > 1e-4:
                    errors.append(f"{location}: availability não fecha com as horas")
        if failures is not None and (failures < 0 or not failures.is_integer()):
            errors.append(f"{location}: failure_events deve ser inteiro não negativo")
        if not row["source_system"] or not row["source_record_id"]:
            errors.append(f"{location}: origem não rastreável")

    for equipment_id in primary_ids:
        count = len(months_by_equipment.get(equipment_id, set()))
        if count != 12:
            errors.append(
                f"equipment-monthly.csv: equipamento primary {equipment_id} possui {count} meses; esperado 12"
            )
    if primary_ids and len(rows) < len(primary_ids) * 12:
        warnings.append("Painel contém menos linhas do que a coorte primary × 12 meses")


def validate_calendar(rows: list[dict[str, str]], errors: list[str], warnings: list[str]) -> None:
    if not rows:
        return
    unique(rows, "phase_id", "phase-calendar.csv", errors)
    periods: list[tuple[date, date, str]] = []
    for line_number, row in enumerate(rows, start=2):
        location = f"phase-calendar.csv:{line_number}"
        start = parse_date(row["period_start"], "period_start", location, errors)
        end = parse_date(row["period_end"], "period_end", location, errors)
        if start and end:
            if end < start:
                errors.append(f"{location}: período termina antes de começar")
            periods.append((start, end, row["phase_id"]))
        if not row["source_document"]:
            errors.append(f"{location}: source_document obrigatório")
    periods.sort()
    for previous, current in zip(periods, periods[1:]):
        if current[0] <= previous[1]:
            errors.append(f"phase-calendar.csv: fases {previous[2]} e {current[2]} se sobrepõem")
    if len(rows) != 4:
        warnings.append(f"Calendário contém {len(rows)} fases; N=64 pressupõe quatro fases para 16 equipamentos")


def validate_barriers(rows: list[dict[str, str]], errors: list[str], warnings: list[str]) -> None:
    if not rows:
        return
    unique(rows, "demand_id", "barrier-demands.csv", errors)
    barrier_counts: Counter[str] = Counter()
    for line_number, row in enumerate(rows, start=2):
        location = f"barrier-demands.csv:{line_number}"
        barrier = row["barrier_id"].upper()
        barrier_counts[barrier] += 1
        if barrier not in {"B1", "B2", "B3", "B4"}:
            errors.append(f"{location}: barrier_id deve ser B1-B4")
        parse_date(row["demand_date"], "demand_date", location, errors)
        if row["barrier_success"] not in {"0", "1"}:
            errors.append(f"{location}: barrier_success deve ser 0 ou 1")
        if barrier == "B3":
            demand_type = row["demand_type"].lower()
            if not any(term in demand_type for term in ("withdraw", "requis", "retirada")):
                errors.append(f"{location}: B3 deve usar requisição/retirada, não SKU-dia")
        if not row["source_system"] or not row["source_record_id"]:
            errors.append(f"{location}: origem não rastreável")
    for barrier in ("B1", "B2", "B3", "B4"):
        if not barrier_counts[barrier]:
            warnings.append(f"Nenhuma demanda encontrada para {barrier}; PFD não poderá ser estimado")


def validate_orders(rows: list[dict[str, str]], errors: list[str], warnings: list[str]) -> None:
    if not rows:
        return
    unique(rows, "work_order_id", "service-orders.csv", errors)
    for line_number, row in enumerate(rows, start=2):
        location = f"service-orders.csv:{line_number}"
        opened = parse_datetime(row["opened_at"], "opened_at", location, errors)
        closed = parse_datetime(row["closed_at"], "closed_at", location, errors)
        if opened and closed and closed < opened:
            errors.append(f"{location}: closed_at anterior a opened_at")
        start = parse_datetime(row["downtime_start"], "downtime_start", location, errors)
        end = parse_datetime(row["downtime_end"], "downtime_end", location, errors)
        duration = parse_float(row["downtime_hours"], "downtime_hours", location, errors)
        if start and end:
            if end < start:
                errors.append(f"{location}: downtime_end anterior a downtime_start")
            elif duration is not None:
                expected = (end - start).total_seconds() / 3600
                if abs(duration - expected) > max(0.02, 0.01 * expected):
                    errors.append(f"{location}: downtime_hours não fecha com início/fim")
        for field in ("planned_flag", "unplanned_downtime_flag"):
            if row[field] not in {"0", "1"}:
                errors.append(f"{location}: {field} deve ser 0 ou 1")
        if not row["source_system"] or not row["source_record_id"]:
            errors.append(f"{location}: origem não rastreável")
    if len(rows) != 1247:
        warnings.append(f"Existem {len(rows)} ordens; o artigo afirma 1.247 e deve ser atualizado")


def validate_finance(rows: list[dict[str, str]], errors: list[str], warnings: list[str]) -> None:
    if not rows:
        return
    unique(rows, "financial_record_id", "financial-records.csv", errors)
    counts: Counter[str] = Counter()
    amounts: defaultdict[str, float] = defaultdict(float)
    for line_number, row in enumerate(rows, start=2):
        location = f"financial-records.csv:{line_number}"
        record_type = row["record_type"].lower()
        status = row["realised_or_estimated"].lower()
        if record_type not in {"investment", "benefit"}:
            errors.append(f"{location}: record_type deve ser investment ou benefit")
        if status not in {"realised", "estimated"}:
            errors.append(f"{location}: realised_or_estimated inválido")
        amount = parse_float(row["amount_brl"], "amount_brl", location, errors)
        if amount is not None:
            if amount < 0:
                errors.append(f"{location}: amount_brl negativo")
            counts[record_type] += 1
            amounts[record_type] += amount
        parse_date(row["record_date"], "record_date", location, errors)
        if not row["source_document"] or not row["source_record_id"]:
            errors.append(f"{location}: origem financeira não rastreável")
    if not counts["investment"] or not counts["benefit"]:
        errors.append("financial-records.csv: investimentos e benefícios são ambos obrigatórios")
    if amounts["investment"]:
        roi = 100 * (amounts["benefit"] - amounts["investment"]) / amounts["investment"]
        warnings.append(
            f"ROI aritmético preliminar dos registros fornecidos: {roi:.3f}% — atualizar o artigo por cálculo"
        )


def main() -> None:
    errors: list[str] = []
    warnings: list[str] = []
    data = {filename: load_csv(filename, errors) for filename in SCHEMAS}

    registry_rows = data["equipment-registry.csv"]
    registry_ids = validate_registry(registry_rows, errors, warnings)
    primary_ids = {
        row["equipment_id"]
        for row in registry_rows
        if row["analysis_role"].strip().lower() == "primary"
    }
    validate_panel(data["equipment-monthly.csv"], registry_ids, primary_ids, errors, warnings)
    validate_calendar(data["phase-calendar.csv"], errors, warnings)
    validate_barriers(data["barrier-demands.csv"], errors, warnings)
    validate_orders(data["service-orders.csv"], errors, warnings)
    validate_finance(data["financial-records.csv"], errors, warnings)

    status = "PASS" if not errors else "FAIL"
    report_lines = [
        f"Empirical input validation: {status}",
        "The validator does not generate or impute observations.",
        "",
        "Row counts:",
        *[f"- {filename}: {len(rows)}" for filename, rows in data.items()],
    ]
    if warnings:
        report_lines.extend(["", "Warnings requiring manuscript reconciliation:"])
        report_lines.extend(f"- {warning}" for warning in warnings)
    if errors:
        report_lines.extend(["", "Blocking errors:"])
        report_lines.extend(f"- {error}" for error in errors)
    else:
        report_lines.extend(
            [
                "",
                "Structural and provenance checks passed.",
                "Statistical results must now be regenerated; this PASS does not validate manuscript claims by itself.",
            ]
        )

    report = "\n".join(report_lines) + "\n"
    (BASE_DIR / "validation-report.txt").write_text(report, encoding="utf-8")
    print(report, end="")
    sys.exit(0 if not errors else 1)


if __name__ == "__main__":
    main()

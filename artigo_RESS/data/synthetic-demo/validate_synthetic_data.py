"""Validate structure, arithmetic and synthetic-data safeguards."""

from __future__ import annotations

import csv
import math
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATASET_ID = "SYNTH-RESS-DEMO-v1"
SEED = "20260713"
ORIGIN = "SYNTHETIC_DEMO_DO_NOT_USE_AS_EMPIRICAL_EVIDENCE"

CSV_FILES = [
    "synthetic_metadata.csv",
    "synthetic_phase_calendar.csv",
    "synthetic_equipment_registry.csv",
    "synthetic_equipment_monthly_panel.csv",
    "synthetic_barrier_demand_events.csv",
    "synthetic_barrier_compliance_summary.csv",
    "synthetic_availability_phase_summary.csv",
    "synthetic_phase_contrasts.csv",
    "synthetic_service_orders_monthly.csv",
    "synthetic_investment_summary.csv",
    "synthetic_annual_benefits.csv",
    "synthetic_roi_by_barrier.csv",
]


def read_csv(filename: str) -> tuple[list[str], list[dict[str, str]]]:
    with (BASE_DIR / filename).open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def main() -> None:
    errors: list[str] = []
    notes: list[str] = []

    def check(condition: bool, message: str) -> None:
        if not condition:
            errors.append(message)

    loaded: dict[str, list[dict[str, str]]] = {}
    for filename in CSV_FILES:
        path = BASE_DIR / filename
        check(path.exists(), f"missing expected file: {filename}")
        if not path.exists():
            continue
        headers, rows = read_csv(filename)
        loaded[filename] = rows
        for required in ("dataset_id", "generator_seed", "data_origin"):
            check(required in headers, f"{filename}: missing safeguard column {required}")
        for row_number, row in enumerate(rows, start=2):
            check(row.get("dataset_id") == DATASET_ID, f"{filename}:{row_number}: wrong dataset_id")
            check(row.get("generator_seed") == SEED, f"{filename}:{row_number}: wrong generator_seed")
            check(row.get("data_origin") == ORIGIN, f"{filename}:{row_number}: wrong data_origin")
        notes.append(f"{filename}: {len(rows)} data rows")

    if errors and any(filename not in loaded for filename in CSV_FILES):
        finish(errors, notes)

    metadata = {
        row["metadata_key"]: row["metadata_value"]
        for row in loaded["synthetic_metadata.csv"]
    }
    check(metadata.get("dataset_status") == "SYNTHETIC_SIMULATION_ONLY", "metadata: unsafe dataset_status")
    check(metadata.get("real_organisation_represented") == "NO", "metadata: real organisation must be NO")
    check("Empirical validation" in metadata.get("prohibited_use", ""), "metadata: prohibited-use warning missing")

    registry = loaded["synthetic_equipment_registry.csv"]
    equipment_ids = [row["equipment_id"] for row in registry]
    check(len(registry) == 23, f"registry: expected 23 equipment, found {len(registry)}")
    check(len(set(equipment_ids)) == 23, "registry: equipment IDs are not unique")
    check(all(item.startswith("SYN_EQ_") for item in equipment_ids), "registry: non-synthetic-looking ID found")
    roles = Counter(row["analysis_role"] for row in registry)
    check(roles == Counter({"model_development": 16, "predictive_holdout": 7}), f"registry: wrong role split {roles}")
    check(all(row["production_line"] in {"PL01", "PL02", "PL03"} for row in registry), "registry: invalid line ID")
    check(all(row["is_real_measurement"] == "0" for row in registry), "registry: a row claims to be real")

    panel = loaded["synthetic_equipment_monthly_panel.csv"]
    check(len(panel) == 23 * 24, f"panel: expected 552 rows, found {len(panel)}")
    keys = [(row["equipment_id"], row["observation_month"]) for row in panel]
    check(len(keys) == len(set(keys)), "panel: duplicate equipment-month key")
    panel_by_equipment: dict[str, list[dict[str, str]]] = defaultdict(list)
    line_by_equipment: dict[str, set[str]] = defaultdict(set)
    for row in panel:
        panel_by_equipment[row["equipment_id"]].append(row)
        line_by_equipment[row["equipment_id"]].add(row["production_line"])
        scheduled = float(row["scheduled_hours"])
        uptime = float(row["uptime_hours"])
        downtime = float(row["downtime_hours"])
        availability = float(row["availability"])
        mtbf = float(row["mtbf_hours"])
        mttr = float(row["mttr_hours"])
        check(0 < availability < 1, f"panel: availability outside (0,1) for {row['equipment_id']} {row['observation_month']}")
        check(int(row["failure_events"]) >= 1, "panel: failure_events must be positive")
        check(abs(scheduled - uptime - downtime) <= 0.011, "panel: scheduled hours do not reconcile")
        check(abs(availability - uptime / (uptime + downtime)) <= 1.1e-6, "panel: availability does not reconcile with hours")
        check(abs(availability - mtbf / (mtbf + mttr)) <= 7e-6, "panel: availability does not reconcile with MTBF/MTTR")
    check(all(len(rows) == 24 for rows in panel_by_equipment.values()), "panel: equipment without 24 months")
    check(all(len(lines) == 1 for lines in line_by_equipment.values()), "panel: production line changes within equipment")

    for equipment_id, rows in panel_by_equipment.items():
        rows.sort(key=lambda row: int(row["month_index"]))
        availabilities: list[float] = []
        for index, row in enumerate(rows):
            availability = float(row["availability"])
            availabilities.append(availability)
            if index < 5:
                check(row["rolling_6m_availability"] == "", f"panel: early rolling value for {equipment_id}")
                check(row["top_event_rolling_6m"] == "", f"panel: early top-event flag for {equipment_id}")
            else:
                expected = statistics.fmean(availabilities[-6:])
                observed = float(row["rolling_6m_availability"])
                check(abs(expected - observed) <= 1.1e-6, f"panel: rolling mean mismatch for {equipment_id}")
                check(int(row["top_event_rolling_6m"]) == int(observed < 0.85), "panel: top-event flag mismatch")

    events = loaded["synthetic_barrier_demand_events.csv"]
    check(len(events) > 0, "barrier events: no events generated")
    demand_ids = [row["demand_id"] for row in events]
    check(len(demand_ids) == len(set(demand_ids)), "barrier events: duplicate demand_id")
    activation_dates = {"B1": "2025-01-01", "B2": "2025-04-01", "B3": "2025-07-01", "B4": "2025-10-01"}
    event_groups: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in events:
        event_groups[row["barrier"]].append(row)
        check(int(row["barrier_success"]) + int(row["barrier_failure"]) == 1, "barrier event: success/failure mismatch")
        check(row["demand_date"] >= activation_dates[row["barrier"]], "barrier event before activation")
        check(row["equipment_id"].startswith("SYN_EQ_"), "barrier event: unsafe equipment ID")
        if row["barrier"] == "B3":
            check(row["demand_type"] == "class_A_spare_withdrawal", "B3 is not based on a withdrawal demand")

    barrier_summary = {row["barrier"]: row for row in loaded["synthetic_barrier_compliance_summary.csv"]}
    check(set(barrier_summary) == {"B1", "B2", "B3", "B4"}, "barrier summary: wrong barrier set")
    for barrier, grouped_events in event_groups.items():
        summary = barrier_summary[barrier]
        demands = len(grouped_events)
        successes = sum(int(row["barrier_success"]) for row in grouped_events)
        failures = demands - successes
        check(int(summary["demands_n"]) == demands, f"{barrier}: demand total mismatch")
        check(int(summary["successes_n"]) == successes, f"{barrier}: success total mismatch")
        check(int(summary["failures_n"]) == failures, f"{barrier}: failure total mismatch")
        check(abs(float(summary["pfd_estimate"]) - failures / demands) <= 1.1e-6, f"{barrier}: PFD mismatch")

    summaries = loaded["synthetic_availability_phase_summary.csv"]
    for summary in summaries:
        selected = [
            row
            for row in panel
            if row["intervention_stage"] == summary["intervention_stage"]
            and (
                summary["analysis_role"] == "all_synthetic_equipment"
                or row["analysis_role"] == summary["analysis_role"]
            )
        ]
        expected_mean = statistics.fmean(float(row["availability"]) for row in selected)
        check(abs(expected_mean - float(summary["mean_availability"])) <= 1.1e-6, "availability summary: mean mismatch")
        check(len(selected) == int(summary["n_equipment_months"]), "availability summary: row-count mismatch")

    contrasts = loaded["synthetic_phase_contrasts.csv"]
    check(len(contrasts) == 12, f"phase contrasts: expected 12 rows, found {len(contrasts)}")
    check(all(row["p_value"] == "NOT_COMPUTED_FOR_SYNTHETIC_DEMO" for row in contrasts), "phase contrasts: unsafe p-value found")

    service_orders = loaded["synthetic_service_orders_monthly.csv"]
    check(len(service_orders) == 24 * 3, f"service orders: expected 72 rows, found {len(service_orders)}")
    service_keys = [(row["observation_month"], row["order_type"]) for row in service_orders]
    check(len(service_keys) == len(set(service_keys)), "service orders: duplicate month/type")
    check(all(int(row["order_count"]) >= 0 for row in service_orders), "service orders: negative count")

    investments = loaded["synthetic_investment_summary.csv"]
    benefits = loaded["synthetic_annual_benefits.csv"]
    roi_rows = loaded["synthetic_roi_by_barrier.csv"]
    investment_components = [row for row in investments if row["barrier"] != "PROGRAMME_TOTAL"]
    benefit_components = [row for row in benefits if row["barrier"] != "PROGRAMME_TOTAL"]
    investment_total = sum(int(row["amount_brl"]) for row in investment_components)
    benefit_total = sum(int(row["annual_benefit_brl"]) for row in benefit_components)
    reported_investment_total = int(next(row for row in investments if row["barrier"] == "PROGRAMME_TOTAL")["amount_brl"])
    reported_benefit_total = int(next(row for row in benefits if row["barrier"] == "PROGRAMME_TOTAL")["annual_benefit_brl"])
    check(investment_total == reported_investment_total, "financials: investment total mismatch")
    check(benefit_total == reported_benefit_total, "financials: benefit total mismatch")
    for row in roi_rows:
        investment = int(row["investment_brl"])
        benefit = int(row["gross_annual_benefit_brl"])
        check(int(row["net_annual_benefit_brl"]) == benefit - investment, "ROI: net benefit mismatch")
        expected_roi = 100 * (benefit - investment) / investment
        expected_payback = 365 * investment / benefit
        check(abs(float(row["roi_pct"]) - expected_roi) <= 0.0006, "ROI: percentage mismatch")
        check(abs(float(row["simple_payback_days"]) - expected_payback) <= 0.0006, "ROI: payback mismatch")

    programme_roi = float(next(row for row in roi_rows if row["barrier"] == "PROGRAMME_TOTAL")["roi_pct"])
    final_summary = next(
        row
        for row in summaries
        if row["analysis_role"] == "all_synthetic_equipment"
        and row["intervention_stage"] == "B1_B2_B3_B4_active"
    )
    final_availability = float(final_summary["mean_availability"])
    check(abs(programme_roi - 682.0) > 1.0, "synthetic ROI is suspiciously matched to the manuscript")
    check(abs(final_availability - 0.9340) > 0.002, "synthetic availability is suspiciously matched to the manuscript")
    notes.append(f"programme synthetic ROI: {programme_roi:.3f}%")
    notes.append(f"final synthetic mean availability: {final_availability:.6f}")
    notes.append(f"barrier demand events: {len(events)}")

    finish(errors, notes)


def finish(errors: list[str], notes: list[str]) -> None:
    status = "PASS" if not errors else "FAIL"
    lines = [
        f"Synthetic dataset validation: {status}",
        f"Dataset: {DATASET_ID}",
        f"Seed: {SEED}",
        f"Origin: {ORIGIN}",
        "",
        "Checks and row counts:",
        *[f"- {note}" for note in notes],
    ]
    if errors:
        lines.extend(["", "Errors:", *[f"- {error}" for error in errors]])
    else:
        lines.extend(
            [
                "",
                "All structural, arithmetic, lineage and synthetic-labelling checks passed.",
                "These files remain simulated examples and are not empirical evidence.",
            ]
        )
    report = "\n".join(lines) + "\n"
    (BASE_DIR / "validation_report.txt").write_text(report, encoding="utf-8")
    print(report, end="")
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()

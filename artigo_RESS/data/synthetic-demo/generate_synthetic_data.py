"""Generate a deterministic, clearly labelled synthetic maintenance dataset.

This package is for method development, code testing and explicitly simulated
examples only. It must not be described as measurements from a real plant.
"""

from __future__ import annotations

import calendar
import csv
import math
import random
import statistics
from collections import defaultdict
from datetime import date
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
SEED = 20260713
DATASET_ID = "SYNTH-RESS-DEMO-v1"
ORIGIN = "SYNTHETIC_DEMO_DO_NOT_USE_AS_EMPIRICAL_EVIDENCE"
rng = random.Random(SEED)


def write_csv(filename: str, fieldnames: list[str], rows: list[dict]) -> None:
    path = BASE_DIR / filename
    metadata_fields = ["dataset_id", "generator_seed", "data_origin"]
    fieldnames = [field for field in fieldnames if field not in metadata_fields] + metadata_fields
    enriched_rows = []
    for row in rows:
        enriched = dict(row)
        enriched["dataset_id"] = DATASET_ID
        enriched["generator_seed"] = SEED
        enriched["data_origin"] = ORIGIN
        enriched_rows.append(enriched)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="raise")
        writer.writeheader()
        writer.writerows(enriched_rows)


def clamp(value: float, lower: float, upper: float) -> float:
    return max(lower, min(upper, value))


def poisson(lam: float) -> int:
    """Knuth sampler; adequate for the small event rates used here."""
    limit = math.exp(-lam)
    product = 1.0
    count = 0
    while product > limit:
        count += 1
        product *= rng.random()
    return count - 1


def quantile(values: list[float], probability: float) -> float:
    ordered = sorted(values)
    if not ordered:
        raise ValueError("quantile requires at least one value")
    if len(ordered) == 1:
        return ordered[0]
    position = (len(ordered) - 1) * probability
    lower = math.floor(position)
    upper = math.ceil(position)
    if lower == upper:
        return ordered[lower]
    weight = position - lower
    return ordered[lower] * (1 - weight) + ordered[upper] * weight


def wilson_interval(successes: int, trials: int, z: float = 1.959963984540054) -> tuple[float, float]:
    if trials <= 0:
        raise ValueError("Wilson interval requires a positive denominator")
    proportion = successes / trials
    denominator = 1 + z * z / trials
    centre = (proportion + z * z / (2 * trials)) / denominator
    half_width = (
        z
        * math.sqrt(proportion * (1 - proportion) / trials + z * z / (4 * trials * trials))
        / denominator
    )
    return max(0.0, centre - half_width), min(1.0, centre + half_width)


def month_sequence(start_year: int, start_month: int, count: int) -> list[date]:
    months: list[date] = []
    year, month = start_year, start_month
    for _ in range(count):
        months.append(date(year, month, 1))
        month += 1
        if month == 13:
            year += 1
            month = 1
    return months


PHASES = [
    ("pre_intervention", "2024-01", "2024-12", 0, "none"),
    ("B1_active", "2025-01", "2025-03", 1, "B1"),
    ("B1_B2_active", "2025-04", "2025-06", 2, "B1|B2"),
    ("B1_B2_B3_active", "2025-07", "2025-09", 3, "B1|B2|B3"),
    ("B1_B2_B3_B4_active", "2025-10", "2025-12", 4, "B1|B2|B3|B4"),
]
PHASE_ORDER = {phase[0]: index for index, phase in enumerate(PHASES)}
PHASE_EFFECT = {
    "pre_intervention": 0.000,
    "B1_active": 0.055,
    "B1_B2_active": 0.103,
    "B1_B2_B3_active": 0.130,
    "B1_B2_B3_B4_active": 0.165,
}


def phase_for(month: date) -> tuple[str, int, str]:
    key = month.strftime("%Y-%m")
    for phase, start, end, index, active in PHASES:
        if start <= key <= end:
            return phase, index, active
    raise ValueError(f"month outside scenario: {key}")


def build_registry() -> list[dict]:
    equipment_classes = [
        "machining_centre",
        "hydraulic_press",
        "robotic_cell",
        "conveyor_system",
        "packaging_cell",
        "industrial_furnace",
    ]
    rows: list[dict] = []
    for number in range(1, 24):
        equipment_id = f"SYN_EQ_{number:03d}"
        line = f"PL{((number - 1) % 3) + 1:02d}"
        role = "model_development" if number <= 16 else "predictive_holdout"
        availability_offset = clamp(rng.gauss(0.0, 0.024), -0.055, 0.055)
        failure_multiplier = clamp(math.exp(-5 * availability_offset + rng.gauss(0, 0.06)), 0.72, 1.38)
        rows.append(
            {
                "equipment_id": equipment_id,
                "production_line": line,
                "equipment_class": equipment_classes[(number - 1) % len(equipment_classes)],
                "criticality": "A" if number % 4 in (0, 1) else "B",
                "commissioning_year": 2008 + ((number * 3) % 15),
                "analysis_role": role,
                "generator_availability_offset": f"{availability_offset:.6f}",
                "generator_failure_multiplier": f"{failure_multiplier:.6f}",
                "is_real_measurement": 0,
                "data_origin": ORIGIN,
            }
        )
    return rows


def build_monthly_panel(registry_rows: list[dict]) -> list[dict]:
    months = month_sequence(2024, 1, 24)
    rolling_history: dict[str, list[float]] = defaultdict(list)
    rows: list[dict] = []
    stage_failure_factor = {0: 1.00, 1: 0.91, 2: 0.79, 3: 0.70, 4: 0.59}

    for month_index, month in enumerate(months, start=1):
        phase, phase_index, active_barriers = phase_for(month)
        quarter = f"Q{((month.month - 1) // 3) + 1}"
        study_period = "pre_intervention" if month.year == 2024 else "sequential_intervention"
        seasonal = 0.009 * math.sin(2 * math.pi * (month.month - 1) / 12)
        calendar_trend = 0.00035 * (month_index - 1)
        days_in_month = calendar.monthrange(month.year, month.month)[1]

        for equipment in registry_rows:
            line_effect = {"PL01": 0.000, "PL02": 0.008, "PL03": -0.006}[
                equipment["production_line"]
            ]
            role_effect = -0.007 if equipment["analysis_role"] == "predictive_holdout" else 0.0
            equipment_offset = float(equipment["generator_availability_offset"])
            target_availability = (
                0.710
                + equipment_offset
                + line_effect
                + role_effect
                + seasonal
                + calendar_trend
                + PHASE_EFFECT[phase]
                + rng.gauss(0.0, 0.016)
            )
            target_availability = clamp(target_availability, 0.575, 0.965)

            scheduled_hours = round(days_in_month * 24 * 0.90 + rng.uniform(-12, 12), 2)
            downtime_hours = round(scheduled_hours * (1 - target_availability), 2)
            uptime_hours = round(scheduled_hours - downtime_hours, 2)
            availability = uptime_hours / (uptime_hours + downtime_hours)

            failure_rate = (
                4.7
                * float(equipment["generator_failure_multiplier"])
                * stage_failure_factor[phase_index]
                * (1 + 0.07 * math.cos(2 * math.pi * (month.month - 1) / 12))
            )
            failure_events = max(1, poisson(failure_rate))
            mtbf_hours = uptime_hours / failure_events
            mttr_hours = downtime_hours / failure_events

            history = rolling_history[equipment["equipment_id"]]
            history.append(availability)
            rolling_value = statistics.fmean(history[-6:]) if len(history) >= 6 else None
            top_event = int(rolling_value < 0.85) if rolling_value is not None else ""

            rows.append(
                {
                    "equipment_id": equipment["equipment_id"],
                    "production_line": equipment["production_line"],
                    "observation_month": month.strftime("%Y-%m"),
                    "month_index": month_index,
                    "study_period": study_period,
                    "quarter": quarter,
                    "intervention_stage": phase,
                    "active_barriers": active_barriers,
                    "analysis_role": equipment["analysis_role"],
                    "scheduled_hours": f"{scheduled_hours:.2f}",
                    "uptime_hours": f"{uptime_hours:.2f}",
                    "downtime_hours": f"{downtime_hours:.2f}",
                    "failure_events": failure_events,
                    "mtbf_hours": f"{mtbf_hours:.6f}",
                    "mttr_hours": f"{mttr_hours:.6f}",
                    "availability": f"{availability:.6f}",
                    "rolling_6m_availability": "" if rolling_value is None else f"{rolling_value:.6f}",
                    "top_event_rolling_6m": top_event,
                    "data_origin": ORIGIN,
                }
            )
    return rows


BARRIER_CONFIG = {
    "B1": {
        "activation_index": 13,
        "rate": 1.65,
        "base_success": 0.80,
        "monthly_learning": 0.008,
        "maximum_success": 0.90,
        "demand_type": "procedure_execution_opportunity",
        "demand_definition": "Audited maintenance task requiring the approved procedure",
    },
    "B2": {
        "activation_index": 16,
        "rate": 1.20,
        "base_success": 0.82,
        "monthly_learning": 0.010,
        "maximum_success": 0.91,
        "demand_type": "scheduled_work_order_due",
        "demand_definition": "Scheduled work order due for on-time closure",
    },
    "B3": {
        "activation_index": 19,
        "rate": 0.95,
        "base_success": 0.93,
        "monthly_learning": 0.006,
        "maximum_success": 0.97,
        "demand_type": "class_A_spare_withdrawal",
        "demand_definition": "Actual Class-A spare-part withdrawal request, not SKU-days",
    },
    "B4": {
        "activation_index": 22,
        "rate": 1.15,
        "base_success": 0.75,
        "monthly_learning": 0.020,
        "maximum_success": 0.84,
        "demand_type": "degradation_signal_review",
        "demand_definition": "Observed degradation signal requiring timely diagnostic action",
    },
}


def build_barrier_events(registry_rows: list[dict], panel_rows: list[dict]) -> list[dict]:
    panel_lookup = {
        (row["equipment_id"], row["observation_month"]): row for row in panel_rows
    }
    months = month_sequence(2025, 1, 12)
    staged_events: list[dict] = []

    for month_position, month in enumerate(months, start=13):
        phase, _, active_string = phase_for(month)
        active_barriers = active_string.split("|") if active_string != "none" else []
        shared_context = "adverse_shared_context" if rng.random() < 0.17 else "normal_context"
        context_penalty = 0.10 if shared_context == "adverse_shared_context" else 0.0

        for equipment in registry_rows:
            equipment_effect = 0.55 * float(equipment["generator_availability_offset"])
            for barrier in active_barriers:
                config = BARRIER_CONFIG[barrier]
                demand_count = poisson(config["rate"])
                months_since_activation = month_position - config["activation_index"]
                success_probability = clamp(
                    min(
                        config["maximum_success"],
                        config["base_success"] + config["monthly_learning"] * months_since_activation,
                    )
                    + equipment_effect
                    - context_penalty,
                    0.52,
                    0.98,
                )
                for _ in range(demand_count):
                    day = rng.randint(1, calendar.monthrange(month.year, month.month)[1])
                    success = int(rng.random() < success_probability)
                    panel_row = panel_lookup[(equipment["equipment_id"], month.strftime("%Y-%m"))]
                    staged_events.append(
                        {
                            "demand_date": date(month.year, month.month, day).isoformat(),
                            "equipment_id": equipment["equipment_id"],
                            "production_line": equipment["production_line"],
                            "analysis_role": equipment["analysis_role"],
                            "intervention_stage": phase,
                            "barrier": barrier,
                            "demand_type": config["demand_type"],
                            "barrier_success": success,
                            "barrier_failure": 1 - success,
                            "shared_context_state": shared_context,
                            "generator_success_probability": f"{success_probability:.6f}",
                            "equipment_month_availability": panel_row["availability"],
                            "equipment_top_event_rolling_6m": panel_row["top_event_rolling_6m"],
                            "data_origin": ORIGIN,
                        }
                    )

    staged_events.sort(key=lambda row: (row["demand_date"], row["equipment_id"], row["barrier"]))
    for index, event in enumerate(staged_events, start=1):
        event["demand_id"] = f"SYN_DEMAND_{index:05d}"
    return staged_events


def build_barrier_summary(event_rows: list[dict]) -> list[dict]:
    grouped: dict[str, list[dict]] = defaultdict(list)
    for row in event_rows:
        grouped[row["barrier"]].append(row)

    rows: list[dict] = []
    for barrier in ("B1", "B2", "B3", "B4"):
        events = grouped[barrier]
        demands = len(events)
        successes = sum(int(event["barrier_success"]) for event in events)
        failures = demands - successes
        pfd_low, pfd_high = wilson_interval(failures, demands)
        rows.append(
            {
                "barrier": barrier,
                "barrier_name": {
                    "B1": "Procedures",
                    "B2": "Planning",
                    "B3": "Materials",
                    "B4": "Proactive maintenance",
                }[barrier],
                "demand_definition": BARRIER_CONFIG[barrier]["demand_definition"],
                "observation_start": min(event["demand_date"] for event in events),
                "observation_end": max(event["demand_date"] for event in events),
                "demands_n": demands,
                "successes_n": successes,
                "failures_n": failures,
                "compliance_rate": f"{successes / demands:.6f}",
                "pfd_estimate": f"{failures / demands:.6f}",
                "pfd_wilson_95_low": f"{pfd_low:.6f}",
                "pfd_wilson_95_high": f"{pfd_high:.6f}",
                "dependency_note": "Shared adverse-month context is intentionally present in the generator",
                "data_origin": ORIGIN,
            }
        )
    return rows


def build_availability_summary(panel_rows: list[dict]) -> list[dict]:
    roles = ["model_development", "predictive_holdout", "all_synthetic_equipment"]
    rows: list[dict] = []
    for role in roles:
        previous_mean: float | None = None
        for phase, start, end, _, _ in PHASES:
            selected = [
                row
                for row in panel_rows
                if row["intervention_stage"] == phase
                and (role == "all_synthetic_equipment" or row["analysis_role"] == role)
            ]
            values = [float(row["availability"]) for row in selected]
            mean_value = statistics.fmean(values)
            sd_value = statistics.stdev(values)
            difference = "" if previous_mean is None else f"{100 * (mean_value - previous_mean):.3f}"
            rows.append(
                {
                    "analysis_role": role,
                    "intervention_stage": phase,
                    "period_start": start,
                    "period_end": end,
                    "n_equipment": len({row["equipment_id"] for row in selected}),
                    "n_equipment_months": len(selected),
                    "mean_availability": f"{mean_value:.6f}",
                    "sd_availability": f"{sd_value:.6f}",
                    "p10_availability": f"{quantile(values, 0.10):.6f}",
                    "p90_availability": f"{quantile(values, 0.90):.6f}",
                    "change_from_prior_stage_pp": difference,
                    "data_origin": ORIGIN,
                }
            )
            previous_mean = mean_value
    return rows


def build_phase_contrasts(panel_rows: list[dict]) -> list[dict]:
    contrast_rng = random.Random(SEED + 991)
    roles = ["model_development", "predictive_holdout", "all_synthetic_equipment"]
    phase_names = [phase[0] for phase in PHASES]
    rows: list[dict] = []

    for role in roles:
        selected = [
            row
            for row in panel_rows
            if role == "all_synthetic_equipment" or row["analysis_role"] == role
        ]
        by_equipment_phase: dict[tuple[str, str], list[float]] = defaultdict(list)
        for row in selected:
            by_equipment_phase[(row["equipment_id"], row["intervention_stage"])].append(
                float(row["availability"])
            )
        equipment_ids = sorted({row["equipment_id"] for row in selected})

        for prior_phase, current_phase in zip(phase_names, phase_names[1:]):
            differences = []
            for equipment_id in equipment_ids:
                prior = statistics.fmean(by_equipment_phase[(equipment_id, prior_phase)])
                current = statistics.fmean(by_equipment_phase[(equipment_id, current_phase)])
                differences.append(100 * (current - prior))

            bootstrap_means: list[float] = []
            for _ in range(5000):
                resample = [differences[contrast_rng.randrange(len(differences))] for _ in differences]
                bootstrap_means.append(statistics.fmean(resample))

            rows.append(
                {
                    "analysis_role": role,
                    "comparison": f"{current_phase}_minus_{prior_phase}",
                    "n_equipment": len(differences),
                    "paired_mean_difference_pp": f"{statistics.fmean(differences):.4f}",
                    "paired_sd_difference_pp": f"{statistics.stdev(differences):.4f}",
                    "bootstrap_95_low_pp": f"{quantile(bootstrap_means, 0.025):.4f}",
                    "bootstrap_95_high_pp": f"{quantile(bootstrap_means, 0.975):.4f}",
                    "method": "paired equipment-level stage means; percentile bootstrap; 5000 resamples",
                    "p_value": "NOT_COMPUTED_FOR_SYNTHETIC_DEMO",
                    "data_origin": ORIGIN,
                }
            )
    return rows


def build_service_orders() -> list[dict]:
    months = month_sequence(2024, 1, 24)
    stage_adjustments = {
        0: {"Preventive": 0, "Corrective": 0, "Predictive": 0},
        1: {"Preventive": 8, "Corrective": -5, "Predictive": 0},
        2: {"Preventive": 14, "Corrective": -11, "Predictive": 2},
        3: {"Preventive": 18, "Corrective": -15, "Predictive": 5},
        4: {"Preventive": 22, "Corrective": -20, "Predictive": 10},
    }
    base = {"Preventive": 29, "Corrective": 55, "Predictive": 4}
    rows: list[dict] = []
    for month in months:
        phase, phase_index, _ = phase_for(month)
        for order_type in ("Preventive", "Corrective", "Predictive"):
            seasonal = 3 * math.sin(2 * math.pi * (month.month - 1) / 12)
            noise = rng.gauss(0, 2.2 if order_type != "Predictive" else 1.0)
            count = max(0, round(base[order_type] + stage_adjustments[phase_index][order_type] + seasonal + noise))
            rows.append(
                {
                    "observation_month": month.strftime("%Y-%m"),
                    "intervention_stage": phase,
                    "order_type": order_type,
                    "order_count": count,
                    "data_origin": ORIGIN,
                }
            )
    return rows


def build_financial_tables() -> tuple[list[dict], list[dict], list[dict]]:
    investment_components = [
        ("B1", "Procedure standardisation and training", 260000),
        ("B1", "Audit design and deployment", 190000),
        ("B2", "CMMS planning module", 260000),
        ("B2", "Planner implementation time", 190000),
        ("B3", "Strategic Class-A spares", 620000),
        ("B3", "Catalogue and criticality review", 130000),
        ("B4", "Condition-monitoring tools", 340000),
        ("B4", "Inspection-route training", 160000),
    ]
    benefit_components = [
        ("B1", "Avoided rework", 850000),
        ("B1", "Reduced downtime through standard work", 1350000),
        ("B2", "Schedule and resource efficiency", 1550000),
        ("B2", "Reduced overtime and emergency mobilisation", 450000),
        ("B3", "Avoided waiting time for critical spares", 1450000),
        ("B3", "Reduced emergency purchasing premium", 350000),
        ("B4", "Avoided breakdown losses", 1900000),
        ("B4", "Quality-loss reduction from early detection", 400000),
    ]

    investments = [
        {
            "barrier": barrier,
            "cost_category": category,
            "amount_brl": amount,
            "assumption_basis": "Synthetic scenario assumption; not an invoice or accounting record",
            "data_origin": ORIGIN,
        }
        for barrier, category, amount in investment_components
    ]
    investments.append(
        {
            "barrier": "PROGRAMME_TOTAL",
            "cost_category": "Total synthetic investment",
            "amount_brl": sum(amount for _, _, amount in investment_components),
            "assumption_basis": "Derived sum of synthetic component assumptions",
            "data_origin": ORIGIN,
        }
    )

    benefits = [
        {
            "barrier": barrier,
            "benefit_category": category,
            "annual_benefit_brl": amount,
            "assumption_basis": "Synthetic scenario assumption; not an observed avoided cost",
            "data_origin": ORIGIN,
        }
        for barrier, category, amount in benefit_components
    ]
    benefits.append(
        {
            "barrier": "PROGRAMME_TOTAL",
            "benefit_category": "Total synthetic gross annual benefit",
            "annual_benefit_brl": sum(amount for _, _, amount in benefit_components),
            "assumption_basis": "Derived sum of synthetic component assumptions",
            "data_origin": ORIGIN,
        }
    )

    investment_by_barrier: dict[str, int] = defaultdict(int)
    benefit_by_barrier: dict[str, int] = defaultdict(int)
    for barrier, _, amount in investment_components:
        investment_by_barrier[barrier] += amount
    for barrier, _, amount in benefit_components:
        benefit_by_barrier[barrier] += amount

    roi_rows: list[dict] = []
    for barrier in ("B1", "B2", "B3", "B4", "PROGRAMME_TOTAL"):
        if barrier == "PROGRAMME_TOTAL":
            investment = sum(investment_by_barrier.values())
            benefit = sum(benefit_by_barrier.values())
        else:
            investment = investment_by_barrier[barrier]
            benefit = benefit_by_barrier[barrier]
        roi_rows.append(
            {
                "barrier": barrier,
                "investment_brl": investment,
                "gross_annual_benefit_brl": benefit,
                "net_annual_benefit_brl": benefit - investment,
                "roi_pct": f"{100 * (benefit - investment) / investment:.3f}",
                "simple_payback_days": f"{365 * investment / benefit:.3f}",
                "calculation_note": "Undiscounted synthetic illustration; no causal attribution implied",
                "data_origin": ORIGIN,
            }
        )
    return investments, benefits, roi_rows


def build_metadata() -> list[dict]:
    values = [
        ("dataset_id", DATASET_ID),
        ("dataset_status", "SYNTHETIC_SIMULATION_ONLY"),
        ("generator_seed", str(SEED)),
        ("generator_version", "1.0"),
        ("generated_on", "2026-07-13"),
        ("scenario_window", "2024-01 through 2025-12"),
        ("equipment_count", "23"),
        ("development_equipment_count", "16"),
        ("holdout_equipment_count", "7"),
        ("intended_use", "Method development, software tests, and figures explicitly labelled simulated"),
        ("prohibited_use", "Empirical validation, evidence about a real plant, or replacement for CMMS records"),
        ("real_organisation_represented", "NO"),
    ]
    return [
        {"metadata_key": key, "metadata_value": value, "data_origin": ORIGIN}
        for key, value in values
    ]


def build_phase_calendar() -> list[dict]:
    return [
        {
            "intervention_stage": phase,
            "period_start": start,
            "period_end": end,
            "stage_index": stage_index,
            "active_barriers": active_barriers,
            "design_note": (
                "Twelve-month pre-period"
                if stage_index == 0
                else "Three-month synthetic sequential activation stage"
            ),
            "data_origin": ORIGIN,
        }
        for phase, start, end, stage_index, active_barriers in PHASES
    ]


def main() -> None:
    registry = build_registry()
    panel = build_monthly_panel(registry)
    barrier_events = build_barrier_events(registry, panel)
    barrier_summary = build_barrier_summary(barrier_events)
    availability_summary = build_availability_summary(panel)
    phase_contrasts = build_phase_contrasts(panel)
    service_orders = build_service_orders()
    investments, benefits, roi = build_financial_tables()

    write_csv("synthetic_metadata.csv", ["metadata_key", "metadata_value", "data_origin"], build_metadata())
    write_csv(
        "synthetic_phase_calendar.csv",
        [
            "intervention_stage",
            "period_start",
            "period_end",
            "stage_index",
            "active_barriers",
            "design_note",
            "data_origin",
        ],
        build_phase_calendar(),
    )
    write_csv(
        "synthetic_equipment_registry.csv",
        [
            "equipment_id",
            "production_line",
            "equipment_class",
            "criticality",
            "commissioning_year",
            "analysis_role",
            "generator_availability_offset",
            "generator_failure_multiplier",
            "is_real_measurement",
            "data_origin",
        ],
        registry,
    )
    write_csv(
        "synthetic_equipment_monthly_panel.csv",
        [
            "equipment_id",
            "production_line",
            "observation_month",
            "month_index",
            "study_period",
            "quarter",
            "intervention_stage",
            "active_barriers",
            "analysis_role",
            "scheduled_hours",
            "uptime_hours",
            "downtime_hours",
            "failure_events",
            "mtbf_hours",
            "mttr_hours",
            "availability",
            "rolling_6m_availability",
            "top_event_rolling_6m",
            "data_origin",
        ],
        panel,
    )
    write_csv(
        "synthetic_barrier_demand_events.csv",
        [
            "demand_id",
            "demand_date",
            "equipment_id",
            "production_line",
            "analysis_role",
            "intervention_stage",
            "barrier",
            "demand_type",
            "barrier_success",
            "barrier_failure",
            "shared_context_state",
            "generator_success_probability",
            "equipment_month_availability",
            "equipment_top_event_rolling_6m",
            "data_origin",
        ],
        barrier_events,
    )
    write_csv(
        "synthetic_barrier_compliance_summary.csv",
        [
            "barrier",
            "barrier_name",
            "demand_definition",
            "observation_start",
            "observation_end",
            "demands_n",
            "successes_n",
            "failures_n",
            "compliance_rate",
            "pfd_estimate",
            "pfd_wilson_95_low",
            "pfd_wilson_95_high",
            "dependency_note",
            "data_origin",
        ],
        barrier_summary,
    )
    write_csv(
        "synthetic_availability_phase_summary.csv",
        [
            "analysis_role",
            "intervention_stage",
            "period_start",
            "period_end",
            "n_equipment",
            "n_equipment_months",
            "mean_availability",
            "sd_availability",
            "p10_availability",
            "p90_availability",
            "change_from_prior_stage_pp",
            "data_origin",
        ],
        availability_summary,
    )
    write_csv(
        "synthetic_phase_contrasts.csv",
        [
            "analysis_role",
            "comparison",
            "n_equipment",
            "paired_mean_difference_pp",
            "paired_sd_difference_pp",
            "bootstrap_95_low_pp",
            "bootstrap_95_high_pp",
            "method",
            "p_value",
            "data_origin",
        ],
        phase_contrasts,
    )
    write_csv(
        "synthetic_service_orders_monthly.csv",
        ["observation_month", "intervention_stage", "order_type", "order_count", "data_origin"],
        service_orders,
    )
    write_csv(
        "synthetic_investment_summary.csv",
        ["barrier", "cost_category", "amount_brl", "assumption_basis", "data_origin"],
        investments,
    )
    write_csv(
        "synthetic_annual_benefits.csv",
        ["barrier", "benefit_category", "annual_benefit_brl", "assumption_basis", "data_origin"],
        benefits,
    )
    write_csv(
        "synthetic_roi_by_barrier.csv",
        [
            "barrier",
            "investment_brl",
            "gross_annual_benefit_brl",
            "net_annual_benefit_brl",
            "roi_pct",
            "simple_payback_days",
            "calculation_note",
            "data_origin",
        ],
        roi,
    )

    print(f"Generated {len(panel)} equipment-month rows and {len(barrier_events)} barrier-demand events.")
    print(f"Output directory: {BASE_DIR}")
    print(f"Data origin label: {ORIGIN}")


if __name__ == "__main__":
    main()

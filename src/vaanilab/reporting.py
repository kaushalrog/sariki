from collections import Counter
from statistics import mean
from typing import Any

from .models import RATING_DIMENSIONS

DIMENSIONS = list(RATING_DIMENSIONS)
DIMENSION_LABELS = {name: name.replace("_", " ").title() for name in DIMENSIONS}


def build_report(ratings: list[dict[str, Any]]) -> dict[str, Any]:
    means = {
        dimension: round(mean([r[dimension] for r in ratings]), 2)
        for dimension in DIMENSIONS
        if ratings
    }
    issue_counts = Counter(tag for row in ratings for tag in row.get("issue_tags", []))
    unique_case_count = len({row.get("case_id") for row in ratings if row.get("case_id")})
    issue_rate = round(sum(bool(row.get("issue_tags")) for row in ratings) / len(ratings), 2) if ratings else 0.0
    return {
        "rating_count": len(ratings),
        "unique_case_count": unique_case_count,
        "voice_labels": sorted({row.get("voice_label") for row in ratings if row.get("voice_label")}),
        "settings_keys": sorted({key for row in ratings for key in row.get("settings", {})}),
        "issue_rate": issue_rate,
        "dimension_means": means,
        "issue_counts": dict(issue_counts.most_common()),
        "reviewer_language_levels": dict(Counter(r.get("reviewer_language_level", "unknown") for r in ratings)),
        "interpretation": "Exploratory team ratings only; not a representative population estimate or validated MOS.",
    }


def report_markdown(report: dict[str, Any]) -> str:
    lines = ["# VaaniLab evaluation report", "", f"- Ratings: {report['rating_count']}", "", "## Dimension means (1–5)"]
    for name, value in report["dimension_means"].items():
        lines.append(f"- {DIMENSION_LABELS[name]}: **{value:.2f}**")
    lines += ["", "## Coverage", f"- Unique cases: {report.get('unique_case_count', 0)}", f"- Issue rate: {report.get('issue_rate', 0.0):.0%}", "- Voice labels: " + (", ".join(report.get("voice_labels", [])) or "none"), ""]
    lines += ["## Observed issue tags"]
    if report["issue_counts"]:
        lines.extend(f"- {tag}: {count}" for tag, count in report["issue_counts"].items())
    else:
        lines.append("- No issue tags recorded yet.")
    lines += ["", "> " + report["interpretation"], ""]
    return "\n".join(lines)

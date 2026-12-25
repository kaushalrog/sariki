from vaanilab.reporting import build_report, report_markdown


def test_report_aggregates_ratings():
    rows = [
        {"intelligibility": 4, "pronunciation": 3, "naturalness": 5,
         "prosodic_fit": 4, "listening_comfort": 4, "text_fidelity": 5,
         "issue_tags": ["proper_noun"], "reviewer_language_level": "native"},
        {"intelligibility": 2, "pronunciation": 2, "naturalness": 3,
         "prosodic_fit": 3, "listening_comfort": 3, "text_fidelity": 4,
         "issue_tags": ["proper_noun", "pause"], "reviewer_language_level": "fluent"},
    ]
    report = build_report(rows)
    assert report["rating_count"] == 2
    assert report["dimension_means"]["pronunciation"] == 2.5
    assert report["issue_counts"]["proper_noun"] == 2
    assert report["unique_case_count"] == 0
    assert report["issue_rate"] == 1.0
    assert "not a representative population estimate" in report["interpretation"]


def test_empty_report_is_safe():
    report = build_report([])
    assert report["rating_count"] == 0
    assert report["dimension_means"] == {}
    assert "No issue tags" in report_markdown(report)
    assert "## Coverage" in report_markdown(report)

def evaluate_report(report_text: str, insights: dict):
    checks = {
        "has_exec_summary": "## Executive Summary" in report_text,
        "has_recommendations": "## Recommendations" in report_text,
        "mentions_top_model": insights["top_model"] in report_text,
        "mentions_top_region": insights["top_region"] in report_text,
        "mentions_sales_trend": insights["sales_trend_direction"] in report_text.lower(),
        "sufficient_length": len(report_text.split()) >= 300,
    }

    score = sum(checks.values()) / len(checks)

    return {
        "checks": checks,
        "score": round(score, 2)
    }

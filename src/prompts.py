def build_report_prompt(payload: dict) -> str:
    return f"""
You are a senior business data scientist.

Write a BUSINESS REPORT in MARKDOWN using ONLY the grounded data below.

STRICT RULES:
- Do NOT invent numbers or trends
- Base conclusions on the INSIGHTS section
- Reference figures using Markdown image syntax
- Maintain executive tone

MANDATORY STRUCTURE (use EXACT headers):

## Executive Summary

## Sales Performance Trends
Include the following figure immediately after the header:
![Sales Trend](figures/sales_trend.png)

## Top-Performing and Underperforming Models or Markets
Include the following figure immediately after the header:
![Revenue by Model](figures/revenue_by_model.png)

## Key Drivers of Sales
Include the following figure immediately after the header:
![Sales by Region](figures/sales_by_region.png)

## Additional Strategic Insights

## Recommendations

GROUND TRUTH METRICS:
{payload["metrics"]}

PRE-COMPUTED INSIGHTS (authoritative):
{payload["insights"]}

DATA SAMPLE (First 20 rows for context):
{payload["grounding_table"].to_markdown(index=False)}

END OF DATA.
"""

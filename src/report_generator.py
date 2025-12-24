from src.llm_client import create_client
from src.prompts import build_report_prompt

def generate_report(analysis_payload: dict, output_path: str) -> str:
    client = create_client()
    prompt = build_report_prompt(analysis_payload)

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={'temperature': 0}
    )

    report_text = response.text

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(report_text)

    return report_text

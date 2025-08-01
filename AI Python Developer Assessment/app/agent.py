import openai
from app.models import ComplianceReport, Violation

openai.api_key = "YOUR_OPENAI_API_KEY"

def analyze_compliance(text: str, guidelines: str) -> ComplianceReport:
    prompt = (
        f"You are an English compliance assistant. "
        f"Here are guidelines:\n{guidelines}\n\n"
        f"Analyze the document below. For each sentence that violates guidelines, "
        f"list the sentence, the issue, and a suggestion in a JSON array."
        f"\n\nDocument:\n{text}"
    )
    resp = openai.ChatCompletion.create(
        model="gpt-3.5-turbo", messages=[{"role": "user", "content": prompt}]
    )
    return ComplianceReport.parse_raw(resp.choices[0].message.content)

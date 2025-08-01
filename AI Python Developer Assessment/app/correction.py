import openai
from app.models import ComplianceReport, Violation

def correct_violations(text: str, guidelines: str, violations_input: list[Violation]) -> ComplianceReport:
    corrected = []
    for viol in violations_input:
        prompt = (
            f"Rewrite the sentence to comply with this guideline:\n{guidelines}\n"
            f"Original: {viol.sentence}\n\n"
        )
        resp = openai.ChatCompletion.create(
            model="gpt-3.5-turbo", messages=[{"role": "user", "content": prompt}]
        )
        corrected_text = resp.choices[0].message.content.strip()
        corrected.append(Violation(
            sentence=viol.sentence,
            issue=viol.issue,
            suggestion=corrected_text
        ))
    report = ComplianceReport(violations=corrected)
    return report

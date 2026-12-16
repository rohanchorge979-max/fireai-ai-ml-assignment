"""Conservative plain-language parser: ambiguous or missing facts require clarification."""
import re

def parse_salary_description(text: str) -> dict:
    s = text.lower().replace(",", "")
    matches = re.findall(r"(?:rs\.?|inr|₹)?\s*(\d{5,8})", s)
    if not matches:
        return {"status": "clarification_required", "question": "What is your annual gross salary in INR?"}
    salary = int(matches[0])
    if len(matches) > 1:
        return {"status": "clarification_required",
                "question": "I found more than one amount. Which amount is your annual gross salary?",
                "candidate_amounts": [int(x) for x in matches]}
    return {"status": "parsed", "data": {"gross_salary": salary}, "assumptions": []}

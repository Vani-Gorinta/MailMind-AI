import json
import re

def parse_json(text):
    """Parse JSON, tolerating code fences and surrounding model text."""
    cleaned = text.strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError:
        start, end = cleaned.find("{"), cleaned.rfind("}")
        if start < 0 or end <= start:
            raise ValueError("The AI response was not valid JSON. Please retry.")
        try:
            data = json.loads(cleaned[start:end+1])
        except json.JSONDecodeError as exc:
            raise ValueError("The AI returned invalid structured data. Please retry.") from exc
    if not isinstance(data, dict):
        raise ValueError("The AI response must be a JSON object.")
    return data

def validate_action(data):
    action = data.get("action")
    allowed = {"Generate Email", "Suggest Reply", "Categorize Email", "Clarification"}
    if action not in allowed:
        raise ValueError("Unsupported action returned by the model.")
    return action

def validate_email(data):
    subject, body = data.get("subject"), data.get("body")
    if not isinstance(subject, str) or not subject.strip():
        raise ValueError("The AI response did not contain a valid email subject.")
    if not isinstance(body, str) or not body.strip():
        raise ValueError("The AI response did not contain a valid email body.")
    return {"subject": subject.strip(), "body": body.strip()}

def validate_category(data):
    category, reason = data.get("category"), data.get("reason")
    if category not in {"Work", "Personal", "Urgent"}:
        raise ValueError("Category must be Work, Personal, or Urgent.")
    if not isinstance(reason, str) or not reason.strip():
        raise ValueError("A short category reason is required.")
    return {"category": category, "reason": reason.strip()}

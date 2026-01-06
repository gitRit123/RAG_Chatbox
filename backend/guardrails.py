# backend/guardrails.py

BLOCKED_WORDS = ["hack", "kill", "illegal"]

def is_safe(question: str) -> bool:
    for word in BLOCKED_WORDS:
        if word in question.lower():
            return False
    return True

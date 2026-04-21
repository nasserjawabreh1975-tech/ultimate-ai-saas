from core.deep_analysis import analyze

def decide(text):
    a = analyze(text)

    # Risk rules
    if a["risk"] == "high":
        return {
            "decision": "blocked",
            "reason": "high risk"
        }

    # Complexity rules
    if a["complexity"] > 80:
        return {
            "decision": "human_review",
            "reason": "too complex"
        }

    # Business logic
    if a["domain"] == "business" and "money" in str(a["entities"]):
        return {
            "decision": "priority",
            "reason": "financial task"
        }

    return {
        "decision": "auto",
        "reason": "safe"
    }

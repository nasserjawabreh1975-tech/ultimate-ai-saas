def route_task(text):
    if "estimate" in text.lower():
        return "estimation_agent"
    if "analyze" in text.lower():
        return "analysis_agent"
    return "default_agent"

def reply(message):
    m = message.lower()

    if "price" in m:
        return "💰 Our plans start at $10/month with powerful AI features."

    if "what" in m or "كيف" in m:
        return "⚡ This platform automates your work using AI agents."

    if "why" in m:
        return "🔥 Because it saves time, reduces cost, and scales your business."

    return "🤖 Tell me your goal and I'll help you."

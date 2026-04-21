from core.deep_analysis import analyze

def calculate(text):
    a = analyze(text)

    base = 1

    # complexity cost
    cost = base + (a["complexity"] * 0.05)

    # domain multiplier
    if a["domain"] == "engineering":
        cost *= 1.5
    if a["domain"] == "business":
        cost *= 1.3

    return round(cost,2)

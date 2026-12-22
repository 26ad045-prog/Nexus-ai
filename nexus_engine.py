"""Transparent, rule-based crisis assessment engine for the Nexus AI student prototype."""

SECTORS = ["Agriculture", "Healthcare", "Transportation", "Energy", "Water", "Environment"]

WEIGHTS = {
    "Agriculture": {"agriculture": 0.45, "water": 0.25, "temperature": 0.20, "rainfall": 0.10},
    "Healthcare": {"healthcare": 0.50, "population": 0.20, "environment": 0.15, "water": 0.15},
    "Transportation": {"transport": 0.55, "rainfall": 0.20, "environment": 0.15, "energy": 0.10},
    "Energy": {"energy": 0.55, "temperature": 0.25, "transport": 0.10, "environment": 0.10},
    "Water": {"water": 0.55, "rainfall": 0.25, "temperature": 0.10, "population": 0.10},
    "Environment": {"environment": 0.50, "temperature": 0.20, "rainfall": 0.20, "agriculture": 0.10},
}

def _clamp(value):
    return max(0.0, min(100.0, float(value)))

def assess_crisis(indicators):
    """Return transparent sector scores, overall score, and illustrative impact links."""
    sector_scores = {}
    for sector, weights in WEIGHTS.items():
        score = sum(_clamp(indicators.get(key, 0)) * weight for key, weight in weights.items())
        sector_scores[sector] = round(score, 1)

    overall = round(sum(sector_scores.values()) / len(sector_scores), 1)
    if overall >= 70:
        level = "High"
    elif overall >= 40:
        level = "Moderate"
    else:
        level = "Low"

    priority = max(sector_scores, key=sector_scores.get)
    impacts = []
    if _clamp(indicators.get("water", 0)) >= 60:
        impacts.append("Water stress may reduce irrigation availability and increase healthcare pressure.")
    if _clamp(indicators.get("temperature", 0)) >= 60:
        impacts.append("High temperature stress may increase energy demand and affect crop conditions.")
    if _clamp(indicators.get("rainfall", 0)) >= 60:
        impacts.append("Rainfall stress may affect transport access, water storage, and agriculture.")
    if _clamp(indicators.get("transport", 0)) >= 60:
        impacts.append("Transport disruption may delay food, medical supplies, and repair resources.")
    if not impacts:
        impacts.append("No high-threshold impact chain was triggered by the current illustrative inputs.")

    return {
        "overall_risk": overall,
        "risk_level": level,
        "priority_sector": priority,
        "sector_scores": sector_scores,
        "impact_chain": impacts,
    }

def get_recommendations(result):
    """Return general, non-emergency planning suggestions based on sector scores."""
    actions = {
        "Agriculture": "Agriculture: review crop advisories, irrigation schedules, and local soil-moisture reports.",
        "Healthcare": "Healthcare: review facility capacity, essential-supply inventories, and public-health updates.",
        "Transportation": "Transportation: inspect critical routes and prepare alternative logistics plans.",
        "Energy": "Energy: review demand forecasts, backup arrangements, and energy-conservation measures.",
        "Water": "Water: monitor storage and distribution, check for leaks, and prioritise essential services.",
        "Environment": "Environment: monitor local environmental indicators and coordinate with relevant agencies.",
    }
    ranked = sorted(result["sector_scores"].items(), key=lambda x: x[1], reverse=True)
    return [actions[name] for name, score in ranked[:3]] + [
        "Coordination: share verified updates between sector teams and record the source and time of each report."
    ]

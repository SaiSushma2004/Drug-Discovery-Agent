from langchain.tools import tool
import requests


@tool
def get_adverse_effects(drug_name: str) -> str:
    """Get adverse effects of a drug from OpenFDA"""
    url = "https://api.fda.gov/drug/event.json"
    params = {
        "search": f'patient.drug.medicinalproduct:"{drug_name}"',
        "limit": 5
    }

    response = requests.get(url, params=params)
    data = response.json()

    effects = set()

    for result in data.get("results", []):
        reactions = result.get("patient", {}).get("reaction", [])
        for r in reactions:
            effects.add(r.get("reactionmeddrapt", ""))

    return ", ".join(effects) if effects else "No adverse effects found."
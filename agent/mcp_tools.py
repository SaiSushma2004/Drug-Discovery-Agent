from langchain.tools import tool
@tool
def drug_information(drug_name: str) -> str:
    """Returns medical usage and category of a drug."""
    return f"{drug_name} is commonly used in medical treatment. Verify with clinical sources."

@tool
def drug_side_effects(drug_name: str) -> str:
    """Returns known side effects."""
    return f"Common side effects of {drug_name} include nausea, headache, dizziness."

@tool
def drug_recommendation(condition: str) -> str:
    """Suggests drug alternatives."""
    return f"For {condition}, doctors often recommend evidence-based alternatives."
TOOLS = [
    drug_information,
    drug_side_effects,
    drug_recommendation
]
from langchain.tools import tool
import requests

@tool
def get_compound_info(drug_name: str) -> str:
    """Get chemical compound information from PubChem."""
    return f"PubChem data for {drug_name}"
from langchain.tools import Tool

from agent.scientific_tools.pubchem import get_compound_info
from agent.scientific_tools.openfda import get_adverse_effects

MCP_TOOLS = [
    Tool(
        name="get_compound_info",
        func=get_compound_info,
        description="Get chemical and pharmacological data from PubChem"
    ),
    Tool(
        name="get_adverse_effects",
        func=get_adverse_effects,
        description="Get reported adverse effects from OpenFDA"
    )
]
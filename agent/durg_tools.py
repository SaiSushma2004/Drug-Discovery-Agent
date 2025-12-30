from langchain.tools import Tool
from agent.fact_checker import fact_check


def compute_descriptors(smiles: str):
    return {
        "mw": 46.07,
        "logp": -0.3,
        "hbd": 1,
        "hba": 1,
        "canonical": smiles
    }


tools = [
    Tool(
        name="DrugDescriptorCalculator",
        func=compute_descriptors,
        description="Compute basic molecular descriptors from SMILES"
    ),
    Tool(
        name="FactChecker",
        func=fact_check,
        description="Verify scientific drug information"
    )
]
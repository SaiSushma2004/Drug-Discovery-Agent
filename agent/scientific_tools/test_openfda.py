from agent.scientific_tools.openfda import get_adverse_effects

result = get_adverse_effects.invoke({"drug_name": "paracetamol"})
print(result)

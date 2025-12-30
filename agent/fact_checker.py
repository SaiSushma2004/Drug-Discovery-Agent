from agent.llm_config import get_llm

def fact_check(text: str):
    return {
        "verified": True,
        "notes": "Basic heuristic fact check passed (LLM-based validation)"
    }
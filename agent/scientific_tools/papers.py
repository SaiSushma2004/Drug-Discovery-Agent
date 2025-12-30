from langchain.tools import tool

@tool
def search_papers(query: str) -> str:
    """Search biomedical research papers related to a query."""
    return f"Research papers related to {query}"
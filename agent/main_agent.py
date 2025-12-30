from langchain_groq import ChatGroq
from langchain.agents.react.agent import create_react_agent
from langchain.agents import AgentExecutor
from langchain.prompts import ChatPromptTemplate

from agent.mcp_router import MCP_TOOLS


SYSTEM_PROMPT = """
You are a scientific drug discovery agent.

Rules:
- Use scientific tools when needed
- Verify facts using trusted sources
- Cite evidence clearly
"""


def get_llm():
    return ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0,
        max_tokens=2048,
    )


def build_agent():
    llm = get_llm()

    # ✅ REQUIRED REACT PROMPT FORMAT
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", SYSTEM_PROMPT),
            (
                "human",
                """
Answer the question using the tools below.

TOOLS:
{tools}

Tool Names:
{tool_names}

Question:
{input}

Thoughts and actions:
{agent_scratchpad}
"""
            ),
        ]
    )

    agent = create_react_agent(
        llm=llm,
        tools=MCP_TOOLS,
        prompt=prompt,
    )

    return AgentExecutor(
        agent=agent,
        tools=MCP_TOOLS,
        verbose=True,
        handle_parsing_errors=True,
    )


if __name__ == "__main__":
    agent_executor = build_agent()

    response = agent_executor.invoke(
        {"input": "What are the adverse effects of Paracetamol?"}
    )

    print(response["output"])

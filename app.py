from agent.main_agent import build_agent

agent = build_agent()
print("🔥 Drug Discovery AGI Ready!")

while True:
    q = input("\nYou: ")
    if q.lower() in ["exit", "quit"]:
        break
    result = agent.invoke({"input": q})
    print("Agent:", result["output"])
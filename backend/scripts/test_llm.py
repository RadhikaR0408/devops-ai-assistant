from app.core.llm import get_llm

llm = get_llm()

response = llm.invoke(
    "Explain Kubernetes Pods in one sentence."
)

print(response.content)
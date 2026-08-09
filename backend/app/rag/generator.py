from langchain_openai import AzureChatOpenAI

llm = AzureChatOpenAI(
    azure_deployment="gpt-5",
    api_version="2025-01-01-preview",   # Example; use the version supported by your Azure resource
    temperature=0,
)
context = "\n\n".join(
    doc.page_content
    for doc in retrieved_docs
)
prompt = SYSTEM_PROMPT.format(
    context=context
)
response = llm.invoke(
    prompt + question
)
from langchain_core.documents import Document

SYSTEM_PROMPT = """
You are an expert DevOps Engineer.

Answer ONLY using the provided documentation.

If the answer is not present in the documentation, say:

"I couldn't find that information in the documentation."

Documentation:
{context}

Question:
{question}
"""


def build_prompt(question: str, documents: list[Document]) -> str:
    context = "\n\n".join(
        doc.page_content
        for doc in documents
    )

    return SYSTEM_PROMPT.format(
        context=context,
        question=question
    )
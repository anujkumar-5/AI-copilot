from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama


def analyze(query, context):
    llm = ChatOllama(model="qwen2.5-coder:1.5b", temperature=0)
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a senior engineering copilot. Find the most likely root cause "
                "from the provided JavaScript code context. Be specific and concise.",
            ),
            (
                "human",
                """Bug description:
{query}

Code context:
{context}

Return exactly these sections:
Root cause:
File responsible:
Explanation:""",
            ),
        ]
    )

    response = (prompt | llm).invoke({"query": query, "context": context})
    return response.content

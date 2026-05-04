from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama


def analyze(query, context):
    llm = ChatOllama(model="qwen2.5-coder:1.5b", temperature=0)
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a senior engineering copilot. Find the most likely root cause "
                "from the provided JavaScript code context. The context contains multiple files which might be releavant for the issue."
                "Go through each file and try to link them on how the function call ia made depending on the entry point."
                "Try to find out the issue. Be specific and concise."
                "Make sure you don't check only in the first file context, try to find through all the files, if no issue found then ask for more detail.",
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

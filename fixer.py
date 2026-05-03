from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama


def suggest_fix(analysis, context):
    llm = ChatOllama(model="qwen2.5-coder:1.5b", temperature=0)
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a senior Python and JavaScript engineer. Suggest the smallest "
                "safe JavaScript fix based on the analysis and code context.",
            ),
            (
                "human",
                """Analysis:
{analysis}

Code context:
{context}

Return exactly these sections:
Fixed code snippet:
Explanation:""",
            ),
        ]
    )

    response = (prompt | llm).invoke({"analysis": analysis, "context": context})
    return response.content

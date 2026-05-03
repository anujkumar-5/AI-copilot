from typing import Any, TypedDict

from langgraph.graph import END, StateGraph
from IPython.display import Image, display
from analyzer import analyze
from fixer import suggest_fix
from retriever import retrieve_with_expansion


class CopilotState(TypedDict, total=False):
    query: str
    docs: list[Any]
    context: str
    analysis: str
    fix: str


def _format_context(docs):
    chunks = []

    for doc in docs:
        file_path = doc.metadata.get("file", "unknown")
        calls = doc.metadata.get("calls", "")
        chunks.append(
            f"File: {file_path}\n"
            f"Calls: {calls}\n"
            "Content:\n"
            f"{doc.page_content}"
        )

    return "\n\n---\n\n".join(chunks)


def build_graph(store):
    graph = StateGraph(CopilotState)

    def retrieve_node(state):
        print(state['query'])
        docs = retrieve_with_expansion(store, state["query"])
        return {"docs": docs, "context": _format_context(docs)}

    def analyze_node(state):
        return {"analysis": analyze(state["query"], state["context"])}

    def fix_node(state):
        return {"fix": suggest_fix(state["analysis"], state["context"])}

    graph.add_node("retrieve", retrieve_node)
    graph.add_node("analyze", analyze_node)
    graph.add_node("fix", fix_node)

    graph.set_entry_point("retrieve")
    graph.add_edge("retrieve", "analyze")
    graph.add_edge("analyze", "fix")
    graph.add_edge("fix", END)

    # app = graph.compile()
    # graph_info = app.get_graph()
    # print("Nodes:", graph_info.nodes)
    # print("Edges:", graph_info.edges)

    return graph.compile()

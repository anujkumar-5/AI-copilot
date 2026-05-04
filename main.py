import os
import ast
import json

from graph import build_graph
from ingestion import load_codebase, enrich_docs
from retriever import build_store

from dotenv import load_dotenv
load_dotenv()

def main():
    codebase_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "node-js-repo"))
    # print("LANGCHAIN_TRACING_V2", os.getenv("LANGCHAIN_TRACING_V2"))
    docs = load_codebase(codebase_path)
    docs = enrich_docs(docs)
    if not docs:
        print(f"No JavaScript files found in {codebase_path}")
        return

    # print('Docs: ', docs)
    store = build_store(docs)
    # # print('Final store: ', store.get(include=["documents", "metadatas", "embeddings"]))
    app = build_graph(store)
    print('Done creating in-memory embeddings and graph')

    query = input("Describe the bug: ").strip()
    if not query:
        print("Bug description is required.")
        return

    result = app.invoke({"query": query})

    print("\n=== Analysis ===\n")
    print(result["analysis"])

    print("\n=== Suggested Fix ===\n")
    print(result["fix"])


if __name__ == "__main__":
    main()

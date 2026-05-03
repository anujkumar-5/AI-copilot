import os

from graph import build_graph
from ingestion import load_codebase
from retriever import build_store


def main():
    codebase_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "node-js-repo"))
    docs = load_codebase(codebase_path)
    print('***************************')
    if not docs:
        print(f"No JavaScript files found in {codebase_path}")
        return

    store = build_store(docs)
    print('Final store: ', store.get())
    app = build_graph(store)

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

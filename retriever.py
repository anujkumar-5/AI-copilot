import uuid

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings


def _calls_to_metadata(calls):
    return ",".join(calls)


def _calls_from_metadata(metadata):
    calls = metadata.get("calls", "")
    if not calls:
        return []
    return [call for call in calls.split(",") if call]


def build_store(docs):
    print('Trying to create embeddings...')
    embeddings = OllamaEmbeddings(model="qwen2.5-coder:1.5b")
    print('Embeddings: ', embeddings)
    documents = [
        Document(
            page_content=doc["content"],
            metadata={
                "file": doc["file"],
                "calls": _calls_to_metadata(doc.get("calls", [])),
            },
        )
        for doc in docs
    ]

    return Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        collection_name=f"ai_copilot_{uuid.uuid4().hex}",
    )


def retrieve_with_expansion(store, query):
    results = store.similarity_search(query, k=2)
    expanded = list(results)

    for doc in results:
        for call in _calls_from_metadata(doc.metadata):
            expanded.extend(store.similarity_search(call, k=1))

    deduped = {}
    for doc in expanded:
        file_path = doc.metadata.get("file", "")
        if file_path and file_path not in deduped:
            deduped[file_path] = doc

    return list(deduped.values())

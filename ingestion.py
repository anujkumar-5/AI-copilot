import os
import sys
from ast_parser import parse_code, extract_calls_ast

def print_tree(node, code, indent=0):
    text = code[node.start_byte:node.end_byte]
    print("  " * indent + f"{node.type}: {text[:40]}")

    for child in node.children:
        print_tree(child, code, indent + 1)

def enrich_docs(docs):
    enriched = []

    for doc in docs:
        code = doc["content"]
        tree = parse_code(code)
        # print('Printing for: ', doc['file'])
        # print_tree(tree.root_node, code)

        calls = extract_calls_ast(tree, code)

        enriched.append({
            **doc,
            "calls": calls
        })

    return enriched


def load_codebase(path):
    docs = []

    for root, _, files in os.walk(path):
        if "node_modules" in root:
            continue

        for file in files:
            if not file.endswith(".js"):
                continue

            full_path = os.path.join(root, file)

            with open(full_path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()

            docs.append(
                {
                    "file": full_path,
                    "content": content,
                }
            )

    return docs
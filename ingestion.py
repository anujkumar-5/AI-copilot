import os
import re

MEMBER_CALL_PATTERN = re.compile(r'(\w+)\.(\w+)')
CALL_PATTERN = re.compile(r"\b(?:[A-Za-z_$][\w$]*\.)?([A-Za-z_$][\w$]*)\s*\(")

JS_KEYWORDS = {
    "if",
    "for",
    "while",
    "switch",
    "catch",
    "function",
    "return",
    "typeof",
    "new",
    "class",
    "import",
    "require",
}


JS_BUILTINS = {"post", "get", "patch", "put", "delete", "Router",
"if", "for", "while", "switch", "catch", "function", "return", "typeof", "new", "class", "import", "require",
"console.error", "console.log", "console.warn", "process.env"}

def extract_function_calls(content):
    calls = set()

    # 1. Capture object.method calls
    for match in MEMBER_CALL_PATTERN.finditer(content):
        obj, method = match.groups()

        # Ignore common framework methods
        if method in JS_BUILTINS:
            continue

        calls.add(f"{obj}.{method}")

    # 2. Fallback: simple function calls (optional)
    for match in CALL_PATTERN.finditer(content):
        name = match.group(1)

        prefix = content[max(0, match.start() - 20):match.start()].strip()
        if prefix.endswith("function"):
            continue

        if name not in JS_BUILTINS:
            calls.add(name)

    return sorted(calls)


def load_codebase(path):
    docs = []

    for root, _, files in os.walk(path):
        if 'node_modules' in root:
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
                    "calls": extract_function_calls(content),
                }
            )

    # for doc in docs:
    #     print(doc['file'], doc['calls'])
    return docs

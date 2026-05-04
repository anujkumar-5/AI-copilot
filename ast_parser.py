from tree_sitter import Parser, Language
import tree_sitter_javascript

parser = Parser()

JS_LANGUAGE = Language(tree_sitter_javascript.language())
parser.language = JS_LANGUAGE


def parse_code(code: str):
    return parser.parse(code.encode("utf-8"))

def extract_calls_ast(tree, code):
    calls = set()

    def walk(node):
        if node.type == "call_expression":
            function_node = node.child_by_field_name("function")

            if function_node:
                call_text = code[
                    function_node.start_byte : function_node.end_byte
                ]
                calls.add(call_text)

        for child in node.children:
            walk(child)

    walk(tree.root_node)
    return list(calls)
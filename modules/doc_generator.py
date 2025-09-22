def generate_docs(code: str) -> str:
    """
    Generates skeleton docstrings for functions and classes in Python code.
    """
    import ast

    try:
        tree = ast.parse(code)
    except SyntaxError:
        return code  # If syntax error, return original code

    lines = code.split("\n")
    new_lines = []
    i = 0

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        added_doc = False

        if stripped.startswith("def "):
            # Insert simple docstring
            indent = " " * (len(line) - len(line.lstrip()) + 4)
            new_lines.append(line)
            new_lines.append(f'{indent}"""Describe function here."""')
            added_doc = True
        elif stripped.startswith("class "):
            indent = " " * (len(line) - len(line.lstrip()) + 4)
            new_lines.append(line)
            new_lines.append(f'{indent}"""Describe class here."""')
            added_doc = True

        if not added_doc:
            new_lines.append(line)
        i += 1

    return "\n".join(new_lines)
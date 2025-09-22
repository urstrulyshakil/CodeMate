import ast

def analyze_code(code: str) -> dict:
    """
    Perform basic offline Python code analysis.
    Returns a dictionary with results.
    """

    analysis = {
        "total_functions": 0,
        "total_classes": 0,
        "long_functions": [],
        "unused_variables": [],
        "syntax_errors": []
    }

    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        analysis["syntax_errors"].append(str(e))
        return analysis

    # Count functions and classes
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            analysis["total_functions"] += 1
            if hasattr(node, 'body') and len(node.body) > 20:  # Example heuristic: long functions
                analysis["long_functions"].append(node.name)
        elif isinstance(node, ast.ClassDef):
            analysis["total_classes"] += 1

    # Simple unused variable detection (variables assigned but never used)
    assigned_vars = set()
    used_vars = set()

    class VarVisitor(ast.NodeVisitor):
        def visit_Assign(self, node):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    assigned_vars.add(target.id)
            self.generic_visit(node)

        def visit_Name(self, node):
            if isinstance(node.ctx, ast.Load):
                used_vars.add(node.id)

    VarVisitor().visit(tree)
    unused_vars = assigned_vars - used_vars
    analysis["unused_variables"] = list(unused_vars)

    return analysis
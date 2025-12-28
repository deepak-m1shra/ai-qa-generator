import ast
import os
import glob

class CodeGraphBuilder:
    def __init__(self):
        self.graph = {
            "steps": [],
            "classes": []
        }

    def analyze_directory(self, directory):
        """Recursively analyzes all .py files in a directory."""
        files = glob.glob(os.path.join(directory, "**/*.py"), recursive=True)
        for file_path in files:
            self._analyze_file(file_path)
        return self.graph

    def _analyze_file(self, file_path):
        with open(file_path, "r") as f:
            try:
                tree = ast.parse(f.read(), filename=file_path)
            except SyntaxError:
                print(f"[WARN] syntax error in {file_path}")
                return

        visitor = CodeVisitor(file_path)
        visitor.visit(tree)
        
        self.graph["steps"].extend(visitor.steps)
        self.graph["classes"].extend(visitor.classes)

class CodeVisitor(ast.NodeVisitor):
    def __init__(self, file_path):
        self.file_path = file_path
        self.steps = []
        self.classes = []

    def visit_FunctionDef(self, node):
        # Check for @step decorators (given, when, then)
        step_pattern = self._get_step_decorator_pattern(node)
        if step_pattern:
            self.steps.append({
                "type": "step_definition",
                "pattern": step_pattern,
                "function_name": node.name,
                "file": self.file_path,
                "line": node.lineno,
                "docstring": ast.get_docstring(node)
            })
        
        # Continue visiting children (in case of nested functions)
        self.generic_visit(node)

    def visit_ClassDef(self, node):
        class_info = {
            "type": "class",
            "name": node.name,
            "file": self.file_path,
            "methods": [],
            "docstring": ast.get_docstring(node)
        }
        
        # Extract methods within the class
        for item in node.body:
            if isinstance(item, ast.FunctionDef):
                class_info["methods"].append({
                    "name": item.name,
                    "docstring": ast.get_docstring(item),
                    "args": [a.arg for a in item.args.args if a.arg != 'self']
                })
        
        self.classes.append(class_info)
        self.generic_visit(node)

    def _get_step_decorator_pattern(self, node):
        """Extracts the pattern string from decorators like @given('pattern')."""
        for decorator in node.decorator_list:
            if isinstance(decorator, ast.Call):
                if hasattr(decorator.func, 'id') and decorator.func.id in ['given', 'when', 'then', 'step']:
                    # Simple case: @given("string")
                    if decorator.args and isinstance(decorator.args[0], ast.Constant):
                        return decorator.args[0].value
                elif isinstance(decorator.func, ast.Attribute) and decorator.func.attr in ['given', 'when', 'then', 'step']:
                    # Module case: @behave.given("string")
                    if decorator.args and isinstance(decorator.args[0], ast.Constant):
                        return decorator.args[0].value
        return None

from ingestion.ast_analyzer import CodeGraphBuilder
import json

def verify_ast():
    builder = CodeGraphBuilder()
    graph = builder.analyze_directory("data/code")
    
    print(json.dumps(graph, indent=2))
    
    # Simple Assertions
    steps = graph['steps']
    classes = graph['classes']
    
    # Check for Login Feature steps
    login_step = next((s for s in steps if "I am on the banking login page" in s['pattern']), None)
    assert login_step is not None, "Failed to find basic login step"
    
    # Check for Complex Mock steps
    complex_step = next((s for s in steps if "I perform a complex action" in s['pattern']), None)
    assert complex_step is not None, "Failed to find complex step"
    
    # Check for Page Object Class
    login_page = next((c for c in classes if c['name'] == 'LoginPage'), None)
    assert login_page is not None, "Failed to find LoginPage class"
    
    # Check for Methods
    method_names = [m['name'] for m in login_page['methods']]
    assert "enter_username" in method_names, "Failed to find enter_username method"
    
    print("\n✅ Verification Successful: AST Analyzer correctly parsed Steps and Classes.")

if __name__ == "__main__":
    verify_ast()

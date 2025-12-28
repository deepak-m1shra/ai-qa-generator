import os
import json
from dotenv import load_dotenv
load_dotenv()

from ingestion.loader import load_docs, load_features
from ingestion.vector_store import KnowledgeBase
from ingestion.ast_analyzer import CodeGraphBuilder
from generation.generator import GherkinGenerator
from generation.code_generator import CodeGenerator
from generation.self_healer import SelfHealer

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
DOCS_DIR = os.path.join(DATA_DIR, "docs")
FEAT_DIR = os.path.join(DATA_DIR, "features")
CODE_DIR = os.path.join(DATA_DIR, "code")
JIRA_FILE = os.path.join(DATA_DIR, "new_requirement_jira.json")

class AutomationPipeline:
    def __init__(self):
        self.kb = KnowledgeBase()
        self.gherkin_gen = GherkinGenerator()
        self.code_gen = CodeGenerator()
        self.healer = SelfHealer()
    
    def ingest_data(self):
        print(">>> 1. INGESTION PHASE")
        # Load Docs
        docs = load_docs(DOCS_DIR)
        features = load_features(FEAT_DIR)
        
        # Analyze Codebase
        print("   - analyzing codebase AST...")
        builder = CodeGraphBuilder()
        graph = builder.analyze_directory(CODE_DIR)
        code_items = graph['steps'] + graph['classes']
        
        # Add to KB
        all_items = docs + features + code_items
        if all_items:
            self.kb.add_documents(all_items)
        else:
            print("No documents found to ingest.")
    
    def generate_test_case(self, jira_data):
        print("\n>>> 2. RETRIEVAL PHASE (Test Case)")
        query = f"{jira_data.get('summary', '')} {jira_data.get('description', '')}"
        context_results = self.kb.query(query)
        
        # Load style guide
        features = load_features(FEAT_DIR)
        
        print("\n>>> 3. GENERATION PHASE (Gherkin)")
        gherkin_output = self.gherkin_gen.generate_feature(jira_data, context_results, features)
        return gherkin_output, context_results

    def generate_automation_code(self, gherkin_content):
        print("\n>>> 4. AUTOMATION PHASE (Code)")
        
        # Retrieve Relevant context for the new Gherkin
        code_context_results = self.kb.query(gherkin_content, n_results=5)
        code_context = []
        if code_context_results and 'metadatas' in code_context_results:
            for i, meta in enumerate(code_context_results['metadatas'][0]):
                if meta.get("type") == "class":
                    code_context.append(code_context_results['documents'][0][i])
        
        code_context_str = "\n---\n".join(code_context)
        print(f"   - Found {len(code_context)} relevant page objects.")

        # Load existing steps (Simulation of scanning the directory)
        # In a real app, we might want to pass this in or scan dynamically
        existing_steps = ""
        if os.path.exists(os.path.join(DATA_DIR, "code/login_steps.py")):
             with open(os.path.join(DATA_DIR, "code/login_steps.py"), "r") as f:
                existing_steps = f.read()

        raw_code = self.code_gen.generate_step_definitions(gherkin_content, existing_steps, code_context_str)
        
        # Self-Healing Loop
        print("   - Validating generated code...")
        is_valid, healed_code, error = self.healer.heal_code(raw_code)
        
        if is_valid:
            print("   - Code validation passed.")
            return healed_code
        else:
            print(f"   [WARN] Code validation failed after retries. Error: {error}")
            return raw_code

def main():
    # Example Usage (CLI)
    pipeline = AutomationPipeline()
    pipeline.ingest_data()
    
    # Load Input
    with open(JIRA_FILE, 'r') as f:
        jira = json.load(f)
        
    # Run Flow
    gherkin, _ = pipeline.generate_test_case(jira)
    print(f"\n[Generated Gherkin]\n{gherkin}")
    
    with open(os.path.join(DATA_DIR, "generated_forgot_password.feature"), "w") as f:
        f.write(gherkin)
        
    code = pipeline.generate_automation_code(gherkin)
    print(f"\n[Generated Code]\n{code}")
    
    with open(os.path.join(DATA_DIR, "code/generated_steps.py"), "w") as f:
        f.write(code)

if __name__ == "__main__":
    main()

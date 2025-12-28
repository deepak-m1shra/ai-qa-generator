import ast
from generation.llm_client import LLMClient

class SelfHealer:
    def __init__(self):
        self.llm = LLMClient()
    
    def heal_code(self, code_content, max_retries=3):
        """
        Validates code and attempts to heal it if errors are found.
        Returns (is_valid, final_code, error_log)
        """
        current_code = code_content
        
        for attempt in range(max_retries + 1):
            print(f"   [SelfHealer] Validation Attempt {attempt+1}...")
            error = self._validate_syntax(current_code)
            
            if not error:
                print("   [SelfHealer] Code is valid! ✅")
                return True, current_code, None
            
            print(f"   [SelfHealer] Syntax Error found: {error}")
            
            if attempt < max_retries:
                print("   [SelfHealer] Attempting to fix with LLM...")
                current_code = self._request_fix(current_code, error)
            else:
                print("   [SelfHealer] Max retries reached. Validation Failed. ❌")
        
        return False, current_code, error

    def _validate_syntax(self, code):
        """Checks for Python syntax errors using ast.parse"""
        try:
            ast.parse(code)
            return None
        except SyntaxError as e:
            return f"{e.msg} at line {e.lineno}\nLine: {e.text}"
        except Exception as e:
            return str(e)

    def _request_fix(self, code, error_msg):
        system_prompt = "Act as a Python Expert. Fix the syntax error in the code. Output ONLY the fixed Python code."
        user_prompt = f"""
        BROKEN CODE:
        ```python
        {code}
        ```
        
        ERROR:
        {error_msg}
        
        TASK:
        Return the fully corrected python code.
        """
        response = self.llm.chat_completion(system_prompt, user_prompt)
        
        # Strip markdown code blocks if present
        response = response.replace("```python", "").replace("```", "").strip()
        return response

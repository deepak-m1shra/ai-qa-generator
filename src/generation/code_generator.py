from generation.llm_client import LLMClient

class CodeGenerator:
    def __init__(self, use_mock_llm=False):
        self.llm = LLMClient()

    def generate_step_definitions(self, gherkin_content, existing_steps, code_context=None):
        """
        Parses the Gherkin content and generates missing step definitions.
        """
        system_prompt = "Act as a SDET (Software Development Engineer in Test). Output only valid Python code."
        user_prompt = self._construct_prompt(gherkin_content, existing_steps, code_context)
        
        return self.llm.chat_completion(system_prompt, user_prompt)

    def _construct_prompt(self, gherkin, existing_steps, code_context):
        prompt = f"""
        INPUT FEATURE:
        {gherkin}
        
        EXISTING STEP DEFINITIONS:
        {existing_steps}
        
        RELEVANT PAGE OBJECTS / HELPER CLASSES (From Knowledge Base):
        {code_context if code_context else "No relevant classes found."}
        
        TASK:
        Generate Python 'behave' step definitions for any steps in the Input Feature 
        that do NOT have a matching step in Existing Step Definitions.
        
        CRITICAL INSTRUCTIONS:
        1. If a relevant Page Object is listed above, YOU MUST USE IT. Initializes it and call its methods.
        2. If a Step requires a new Page Object Method, generate the method stub inside a comment or separate block.
        3. Use Selenium/WebDriver style code.
        """
        return prompt

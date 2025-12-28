import json
from generation.llm_client import LLMClient

class GherkinGenerator:
    def __init__(self, use_mock_llm=False): # Deprecated flag, kept for compatibility
        self.llm = LLMClient()

    def generate_feature(self, jira_context, retrieved_docs, relevant_snips):
        system_prompt = "Act as a QA Automation Engineer. Output only valid Gherkin."
        user_prompt = self._construct_prompt(jira_context, retrieved_docs, relevant_snips)
        
        return self.llm.chat_completion(system_prompt, user_prompt)

    def _construct_prompt(self, jira, docs, snips):
        prompt = f"""
        TASK:
        Write a Gherkin Feature file for the new requirement.
        Reuse existing steps where possible (see Style Guide).
        
        CONTEXT FROM DOCS:
        {docs}
        
        EXISTING SCENARIOS (Style Guide):
        {snips}
        
        NEW REQUIREMENT (JIRA):
        {json.dumps(jira, indent=2)}
        """
        return prompt

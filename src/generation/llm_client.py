import os
import time

class LLMClient:
    def __init__(self, verbose=True):
        self.verbose = verbose
        # Prioritize Gemini
        self.gemini_key = os.getenv("GEMINI_API_KEY")
        self.openai_key = os.getenv("OPENAI_API_KEY")
        
        if self.gemini_key:
            self.provider = "gemini"
            import google.generativeai as genai
            genai.configure(api_key=self.gemini_key)
            self.model = genai.GenerativeModel('gemini-2.0-flash')
        elif self.openai_key:
            self.provider = "openai"
            from openai import OpenAI
            self.client = OpenAI(api_key=self.openai_key)
            self.model_name = "gpt-4"
        else:
            self.provider = "mock"

    def chat_completion(self, system_prompt, user_prompt):
        full_prompt = f"SYSTEM: {system_prompt}\nUSER: {user_prompt}"
        
        if self.verbose:
            print("\n" + "="*40)
            print(f">>> SENDING PROMPT TO LLM ({self.provider.upper()})")
            print("="*40)
            print(full_prompt)
            print("="*40 + "\n")

        if self.provider == "gemini":
            return self._call_gemini(system_prompt, user_prompt)
        elif self.provider == "openai":
            return self._call_openai(system_prompt, user_prompt)
        else:
            print("[WARN] No API Keys found. Returning SIMULATED Response.")
            return self._get_simulated_response(user_prompt)

    def _call_gemini(self, system_prompt, user_prompt):
        try:
            # Gemini doesn't have a strict 'system' role in the same way as OpenAI in 1.0, 
            # but usually we prepend it or use instructions. 
            # 1.5-flash supports system instructions, but for simplicity we prepend.
            combined_prompt = f"{system_prompt}\n\n{user_prompt}"
            response = self.model.generate_content(combined_prompt)
            content = response.text
            self._log_response(content)
            return content
        except Exception as e:
            print(f"[ERROR] Gemini API Call failed: {e}")
            return self._get_simulated_response(user_prompt)

    def _call_openai(self, system_prompt, user_prompt):
        try:
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.2
            )
            content = response.choices[0].message.content
            self._log_response(content)
            return content
        except Exception as e:
            print(f"[ERROR] OpenAI API Call failed: {e}")
            return self._get_simulated_response(user_prompt)

    def _log_response(self, content):
        if self.verbose:
            print("\n" + "="*40)
            print("<<< RECEIVED RESPONSE FROM LLM")
            print("="*40)
            print(content)
            print("="*40 + "\n")

    def _get_simulated_response(self, prompt):
        """Returns a high-quality simulated response based on the prompt content."""
        time.sleep(1.5) # Simulate latency
        if "Gherkin" in prompt:
            return """Feature: Forgot Password Flow
  As a user
  I want to reset my password
  So that I can regain access to my account

  Scenario: Verify email for password reset
    Given I am on the banking login page
    When I click the "Forgot Password" link
    Then I should be redirected to the recover page
    When I enter valid email "testuser@example.com"
    And I click the submit button
    Then I should see the Verify OTP screen"""
            
        elif "Python 'behave'" in prompt:
            return """from behave import when, then

@when('I click the "Forgot Password" link')
def step_impl(context):
    context.driver.find_element_by_link_text("Forgot Password").click()

@then('I should be redirected to the recover page')
def step_impl(context):
    assert "recover" in context.driver.current_url

@when('I enter valid email "{email}"')
def step_impl(context, email):
    context.driver.find_element_by_id("email").send_keys(email)

@when('I click the submit button')
def step_impl(context):
    context.driver.find_element_by_id("submit-btn").click()

@then('I should see the Verify OTP screen')
def step_impl(context):
    assert context.driver.find_element_by_id("otp-input").is_displayed()"""
        
        return "ERROR: Unknown prompt context for simulation."

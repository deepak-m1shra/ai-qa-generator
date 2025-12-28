from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@given('I am on the banking login page')
def step_impl(context):
    context.driver.get("https://mock-bank.com/login")

@when('I enter valid username "{username}"')
def step_impl(context, username):
    context.driver.find_element(By.ID, "username").send_keys(username)

@when('I enter valid password "{password}"')
def step_impl(context, password):
    context.driver.find_element(By.ID, "password").send_keys(password)

@when('I enter invalid password "{password}"')
def step_impl(context, password):
    context.driver.find_element(By.ID, "password").send_keys(password)

@when('I click the login button')
def step_impl(context):
    context.driver.find_element(By.ID, "login-btn").click()

@then('I should be redirected to the dashboard')
def step_impl(context):
    assert "dashboard" in context.driver.current_url

@then('I should see the "{message}" message')
def step_impl(context, message):
    assert message in context.driver.page_source

@then('I should see an error message "{message}"')
def step_impl(context, message):
    error_element = context.driver.find_element(By.CLASS_NAME, "error-msg")
    assert message in error_element.text

@then('I should see a "Forgot Password" link')
def step_impl(context):
    try:
        context.driver.find_element(By.LINK_TEXT, "Forgot Password")
    except:
        assert False, "Forgot Password link not found"

@when('I click the "Forgot Password" link')
def step_impl(context):
    context.driver.find_element(By.LINK_TEXT, "Forgot Password").click()

@then('I should be redirected to the "/recover" page')
def step_impl(context):
    WebDriverWait(context.driver, 10).until(EC.url_contains("/recover"))
    assert "/recover" in context.driver.current_url

@when('I enter my registered email address "{email}"')
def step_impl(context, email):
    # Assuming there is an email input field with id "email"
    context.driver.find_element(By.ID, "email").send_keys(email)

@when('I enter an unregistered email address "{email}"')
def step_impl(context, email):
    context.driver.find_element(By.ID, "email").send_keys(email)

@when('I click the "Submit" button')
def step_impl(context):
    # Assuming the submit button has an id "submit-btn"
    context.driver.find_element(By.ID, "submit-btn").click()

@then('I should see the OTP verification screen')
def step_impl(context):
    # Add assertion to check if OTP verification screen is displayed
    # For example, check if a specific element is present on the OTP screen
    try:
        WebDriverWait(context.driver, 10).until(
            EC.presence_of_element_located((By.ID, "otp-input"))
        )
        assert True # If OTP input is present, consider the screen displayed
    except:
        assert False, "OTP Verification screen not displayed"
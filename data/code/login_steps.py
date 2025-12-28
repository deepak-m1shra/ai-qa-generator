from behave import given, when, then
from selenium import webdriver

@given('I am on the banking login page')
def step_impl(context):
    context.driver.get("https://mock-bank.com/login")

@when('I enter valid username "{username}"')
def step_impl(context, username):
    context.driver.find_element_by_id("username").send_keys(username)

@when('I enter valid password "{password}"')
def step_impl(context, password):
    context.driver.find_element_by_id("password").send_keys(password)

@when('I enter invalid password "{password}"')
def step_impl(context, password):
    context.driver.find_element_by_id("password").send_keys(password)

@when('I click the login button')
def step_impl(context):
    context.driver.find_element_by_id("login-btn").click()

@then('I should be redirected to the dashboard')
def step_impl(context):
    assert "dashboard" in context.driver.current_url

@then('I should see the "{message}" message')
def step_impl(context, message):
    assert message in context.driver.page_source

@then('I should see an error message "{message}"')
def step_impl(context, message):
    error_element = context.driver.find_element_by_class_name("error-msg")
    assert message in error_element.text

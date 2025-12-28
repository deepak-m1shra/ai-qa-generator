from behave import given, when, then

class LoginPage:
    """Page Object for the Login Page. Contains login form, forgot password link."""
    def __init__(self, driver):
        self.driver = driver

    def enter_username(self, username):
        """Enters username into the field"""
        pass

    def enter_password(self, password):
        pass

@given("I am on the complex login page")
def step_impl(context):
    """Navigates to the login page"""
    page = LoginPage(context.driver)
    pass

@when("I perform a complex action")
def step_complex(context):
    pass

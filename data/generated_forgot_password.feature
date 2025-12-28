```gherkin
Feature: Forgot Password Flow

  Scenario: Navigate to Forgot Password page
    Given I am on the banking login page
    Then I should see a "Forgot Password" link

  Scenario: Initiate Forgot Password process with valid email
    Given I am on the banking login page
    When I click the "Forgot Password" link
    Then I should be redirected to the "/recover" page
    When I enter my registered email address "test@example.com"
    And I click the "Submit" button
    Then I should see the OTP verification screen

  Scenario: Initiate Forgot Password process with invalid email
    Given I am on the banking login page
    When I click the "Forgot Password" link
    Then I should be redirected to the "/recover" page
    When I enter an unregistered email address "invalid@example.com"
    And I click the "Submit" button
    Then I should see an error message "Email not found"
```
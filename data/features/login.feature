Feature: User Login
  As a bank customer
  I want to log in to my account
  So that I can manage my finances

  @smoke @regression
  Scenario: Successful login with valid credentials
    Given I am on the banking login page
    When I enter valid username "testuser"
    And I enter valid password "password123"
    And I click the login button
    Then I should be redirected to the dashboard
    And I should see the "Welcome, Test User" message

  Scenario: Login failure with invalid password
    Given I am on the banking login page
    When I enter valid username "testuser"
    And I enter invalid password "wrongpass"
    And I click the login button
    Then I should see an error message "Invalid credentials"

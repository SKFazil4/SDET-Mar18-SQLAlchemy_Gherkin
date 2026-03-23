Feature: Social Level 2 Media Management

  Scenario: Get users whose username starts with "j"
    Given the database has user records
    When I retrieve users whose username starts with "j"
    Then I should get a list of users
    And each user's username should start with "j"

  Scenario: Get posts where title contains "AI"
    Given the database has posts
    When I retrieve posts whose title contains "AI"
    Then I should get a list of posts
    And each post's title should include the word "AI"

  Scenario: Get tags with specific names
    Given the database has tags
    When I retrieve tags with names "AI" or "Python"
    Then I should get a list of tags
    And each tag's name should be either "AI" or "Python"
Feature: Social Level 1 Media Management
  Scenario: Get all users from the system
    Given the database has user records
    When I retrieve all users
    Then I should get a list of users
    And each user should have username and email

  Scenario: Get all users with only username and email
    Given the database has user records with username and email only
    When I retrieve all users
    Then I should get a list of users
    And each user should have username and email

  Scenario: Find a user by username
    Given the database has "John" as username
    When I retrieve the data
    Then I should see the username "John" and email

  Scenario: Get all posts
    Given the database has posts
    When I retrieve all posts
    Then I should get a list of all posts
    And each post should have a title and content

  Scenario: Get posts with a specific title
    Given the database has posts
    When I retrieve posts with title "Ethics in AI"
    Then I should get posts that have the title "Ethics in AI"
    And each post should include its content

  Scenario: Get all tags sorted by name ascending
    Given the database has tags
    When I retrieve all tags sorted by name in ascending order
    Then I should get a list of tags sorted alphabetically

  Scenario: Get all posts sorted by title descending
    Given the database has posts
    When I retrieve all posts sorted by title in descending order
    Then the posts should be sorted from Z to A based on title
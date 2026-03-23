Feature: Social Level 5 Media Management
  Scenario: Count posts per user
    Given the database has users and posts
    And users have posts
    When I count the number of posts for each user
    Then I should get a list of records
    And each record should include a username and the corresponding post count

  Scenario: Count usage of each tag
    Given the database has tags and post-tag associations
    And posts have tags
    When I count how many times each tag is used
    Then I should get a list of records
    And each record should include the tag name and its usage count
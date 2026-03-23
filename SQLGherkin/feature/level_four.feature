Feature: Social Level 4 Media Management
  Scenario: Get username and their post titles
    Given the database has users and posts
    And users have posts
    When I retrieve all posts with their corresponding usernames
    Then I should get a list of records
    And each record should include a username and post title

  Scenario: Get post titles with their tags
    Given the database has posts, tags, and post-tag associations
    And posts have tags
    When I retrieve all post titles with their associated tag names
    Then I should get a list of records
    And each record should include a post title and tag name


  Scenario: Get users with at least one post
    Given the database has users and posts
    And some users have posts
    When I retrieve all users who have one or more posts
    Then I should get a list of users
    And each user should have at least one post
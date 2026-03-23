Feature: Social Level 3 Media Management

  Scenario: Get a user's profile bio
    Given a user "Alice" exists in the system
    And the user has a profile
    When I retrieve the user "Alice"
    Then I should see the user's profile bio

  Scenario: Get all posts for a specific user
    Given a user "Bob" exists in the system
    And the user has posts
    When I retrieve all posts written by "Bob"
    Then I should get a list of posts
    And each post should belong to "Bob"


  Scenario: Get all tags of a specific post
    Given a post "Ethics in AI" exists in the system
    And the post has tags
    When I retrieve all tags for the post "Ethics in AI"
    Then I should get a list of tags associated with the post


  Scenario: Get all posts with a specific tag
    Given a tag "Programming" exists in the system
    And the tag is associated with posts
    When I retrieve all posts with the tag "Programming"
    Then I should get a list of posts
    And each post should be associated with the tag "Programming"
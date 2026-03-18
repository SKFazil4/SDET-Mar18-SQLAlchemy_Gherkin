Feature: Level_2 Social media

  Scenario: Get users whose username starts with "j"
  Given the database has user records
  When I retrieve users whose username starts with "j"
  Then I should get a list of users
  And each user's username should start with "j"


    Scenario: Get posts where title contains "Post"
  Given the database has posts
  When I retrieve posts whose title contains "Post"
  Then I should get a list of posts
  And each post's title should include the word "Post"


      Scenario: Get tags with specific names
  Given the database has tags
  When I retrieve tags with names "Python" or "SQLAlchemy"
  Then I should get a list of tags
  And each tag's name should be either "Python" or "SQLAlchemy"
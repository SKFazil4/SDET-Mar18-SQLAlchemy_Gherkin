from pytest_bdd import scenario, given, when, then, parsers
from SQLServer_code import session, User, Profile, Post, Tag, PostTag

@scenario("../feature/level_one.feature","Get all users from the system")
def test_get_all_users():
    pass

@scenario("../feature/level_one.feature","Get all users with only username and email")
def test_user_by_username_email():
    pass

@scenario("../feature/level_one.feature", "Find a user by username")
def test_user_existing():
    pass

@scenario("../feature/level_one.feature", "Get all posts")
def test_get_all_posts():
    pass

@scenario("../feature/level_one.feature", "Get posts with a specific title")
def test_get_post_by_title():
    pass

@scenario("../feature/level_one.feature", "Get all tags sorted by name ascending")
def test_get_tags_sorted():
    pass

@scenario("../feature/level_one.feature", "Get all posts sorted by title descending")
def test_get_tags_sorted_by_desc():
    pass

#1 Get all users from the system

@given("the database has user records")
def get_the_users_data(context):
    context["users"] = session.query(User).all()

@when("I retrieve all users")
def get_all_users_as_result(context):
    context["result"] = context["users"]

@then("I should get a list of users")
def check_users_list(context):
    assert len(context["result"]) > 0

@then("each user should have username and email")
def check_users_details_from_result(context):
    for user in context["result"]:
        assert user.username is not None
        assert user.email is not None

#2 Get all users with only username and email

@given("the database has user records with username and email only")
def get_the_users_data_with_username_email(context):
    context["users"] = session.query(User.username, User.email).all()

#3 Find a user by username

@given(parsers.parse('the database has "{name}" as username'))
def get_the_user_detail(context, name):
    context["user"] = session.query(User).filter_by(username = name).first()

@when("I retrieve the data")
def get_user_detail_as_result(context):
    context["result"] = context["user"]

@then(parsers.parse('I should see the username "{name}" and email'))
def verify_user_details(context, name):
    user = context["user"]
    assert user.username is not None
    assert user.email is not None
    assert user.username == name

#4 Get all posts

@given("the database has posts")
def get_posts_details(context):
    context["posts"] = session.query(Post)
@when("I retrieve all posts")
def retrieve_post_data(context):
    context["result"] = context["posts"].all()
@then("I should get a list of all posts")
def check_posts_len(context):
    posts = context["posts"].all()
    assert len(posts) > 0
@then("each post should have a title and content")
def check_post_data(context):
    posts = context["result"]
    for post in posts:
        assert post.title is not None
        assert post.content is not None

#5 Get posts with a specific title
@when(parsers.parse('I retrieve posts with title "{title}"'))
def get_post_by_title(context, title):
    context["post"] = context["posts"].filter_by(title=title).first()
@then(parsers.parse('I should get posts that have the title "{title}"'))
def check_post_have_req_title(context, title):
    assert context["post"].title == title
@then("each post should include its content")
def check_post_includes_title_content(context):
    post = context["post"]
    assert post.title is not None
    assert post.content is not None

#6 Get all tags sorted by name ascending

@given("the database has tags")
def get_the_tags_data(context):
    context["tags"] = session.query(Tag)
@when("I retrieve all tags sorted by name in ascending order")
def get_the_tags_in_order(context):
    context["result"] = context["tags"].order_by().all()
@then("I should get a list of tags sorted alphabetically")
def check_result_is_sorted(context):
    sorted_by_code = []
    sorted_by_sql = []
    tags = context["tags"].all()
    results = context["result"]
    for i in range(min(len(results),len(tags))):
        sorted_by_code.append(tags[i].name)
        sorted_by_sql.append(results[i].name)
    sorted_by_code.sort(key=str.lower)
    assert sorted_by_code == sorted_by_sql

#7 Get all posts sorted by title descending
@when("I retrieve all posts sorted by title in descending order")
def retrieve_posts_by_order(context):
    context["result"] = context["posts"].order_by(Post.title.desc()).all()
@then("the posts should be sorted from Z to A based on title")
def check_posts_order_in_desc(context):
    sorted_by_code = context["posts"].all()
    sorted_by_code.sort(key=lambda post: post.title.lower(), reverse=True)
    sorted_by_sql = context["result"]

    for i in range(min(len(sorted_by_code),len(sorted_by_sql))):
        assert sorted_by_sql[i].title == sorted_by_code[i].title
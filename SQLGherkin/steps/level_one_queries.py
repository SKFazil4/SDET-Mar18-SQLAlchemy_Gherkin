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

#1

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

#2

@given("the database has user records with username and email only")
def get_the_users_data_with_username_email(context):
    context["users"] = session.query(User.username, User.email).all()

#3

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

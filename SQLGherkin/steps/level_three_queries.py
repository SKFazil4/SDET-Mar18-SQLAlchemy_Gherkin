from pytest_bdd import scenario, given, when, then, parsers
from SQLServer_code import session, User, Profile, Post, Tag, PostTag
from sqlalchemy import select


@scenario("../feature/Level_three.feature","Get a user's profile bio")
def test_get_user_profile_bio():
    pass


@scenario("../feature/Level_three.feature","Get all posts for a specific user")
def test_get_posts_specific_user():
    pass



#1 Get a user's profile bio
@given(parsers.parse('a user "{name}" exists in the system'))
def get_user_details(context, name):
    stmt = select(User).where(User.username == name)
    user = session.scalar(stmt)
    context["user"] = user

@given("the user has a profile")
def check_user_exist(context):
    user = context["user"]
    if user.profile:
        assert user.profile.bio is not None

@when(parsers.parse('I retrieve the user "{name}"'))
def retrieve_user(context, name):
    stmt = select(User).join(Profile, User.id == Profile.user_id).where(User.username == name)
    context["result"] = session.scalar(stmt)

@then("I should see the user's profile bio")
def check_user_profile(context):
    user = context["result"]
    assert user.profile.bio is not None


#2 Get all posts for a specific user
@given("the user has posts")
def check_user_post(context):
    user = context["user"]
    assert len(user.posts) > 0
    assert user.posts[0].title is not None

@when(parsers.parse('I retrieve all posts written by "{name}"'))
def get_posts_username_based(context, name):
    user = context["user"]
    print(user.posts)
    context["posts"] = user.posts
    pass

@then("I should get a list of posts")
def check_posts_count(context):
    posts = context["posts"]
    assert len(posts) > 0

@then(parsers.parse('each post should belong to "{name}"'))
def check_posts_belong_to_user(context,name):
    posts = context["posts"]
    for post in posts:
        assert post.user.username == name
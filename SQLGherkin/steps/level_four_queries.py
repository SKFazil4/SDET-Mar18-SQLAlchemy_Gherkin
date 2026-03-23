from pytest_bdd import scenario, given, when, then, parsers
from sqlalchemy import select
from SQLServer_code import User, Post, Tag, PostTag, Profile, session



@scenario("../feature/level_four.feature","Get username and their post titles")
def test_username_posts():
    pass
@scenario("../feature/level_four.feature","Get post titles with their tags")
def test_post_titles_with_tags():
    pass
@scenario("../feature/level_four.feature","Get users with at least one post")
def test_users_with_post():
    pass

#1 Get username and their post titles
@given("the database has users and posts")
def get_users_posts_details(context):
    stmt = select(User)
    users = session.scalars(stmt).all()
    context["users"] = users

@given("users have posts")
def get_users_with_posts(context):
    users = context["users"]
    for user in users:
        assert user.posts is not None

@when("I retrieve all posts with their corresponding usernames")
def retrieve_all_posts_by_username(context):
    stmt = select(User, Post).join(Post, Post.user_id == User.id)
    result = session.execute(stmt)
    records = result.all()
    context["records"] = records
    assert records is not None

@then("I should get a list of records")
def check_records_list(context):
    records = context["records"]
    assert isinstance(records,list)

@then("each record should include a username and post title")
def check_username_title_exist(context):
    records = context["records"]
    for user, post in records:
        assert user.username is not None
        assert post.title is not None

#2 Get post titles with their tags

@given("the database has posts, tags, and post-tag associations")
def get_post_tag_details(context):
    stmt = (select(Post, Tag)
            .join(PostTag, PostTag.post_id == Post.id)
            .join(Tag, Tag.id == PostTag.tag_id)
            )
    result = session.execute(stmt)
    post_tags = result.all()
    context["post_tags"] = post_tags
    assert post_tags is not None

@given("posts have tags")
def post_tags_availability(context):
    post_tags = context["post_tags"]
    assert post_tags[0][0].title
    assert post_tags[0][1].name

@when("I retrieve all post titles with their associated tag names")
def retrieve_post_tags(context):
    records = context["post_tags"]
    assert records is not None

@then("I should get a list of records")
def check_record_list(context):
    records = context["post_tags"]
    assert isinstance(records, list)
    assert len(records) > 0
@then("each record should include a post title and tag name")
def check_record_with_post_title_tag_name(context):
    records = context["post_tags"]
    for post, tag in records:
        assert post.title
        assert tag.name


#3 Get users with at least one post
@given("some users have posts")
def get_users_have_posts(context):
    users = context["users"]
    for user in users:
        assert user.posts is not None
@when("I retrieve all users who have one or more posts")
def retrieve_user_with_posts(context):
    stmt = select(User, Post).join(Post, Post.user_id == User.id)
    result = session.execute(stmt)
    records = result.all()
    context["records"] = records
    assert records is not None

@then("I should get a list of users")
def check_users_list(context):
    users = context["users"]
    assert isinstance(users, list)
    assert len(users) > 0

@then("each user should have at least one post")
def check_user_has_posts(context):
    records = context["records"]
    for user, post in records:
        assert len(user.posts) > 0
from pytest_bdd import scenario, given, when, then, parsers
from sqlalchemy import select
from SQLServer_code import User, Post, Tag, PostTag, Profile, session

@scenario("../feature/level_five.feature", "Count posts per user")
def test_posts_per_user():
    pass

@scenario("../feature/level_five.feature", "Count usage of each tag")
def test_tag_usage():
    pass

#1 Count posts per user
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
@when("I count the number of posts for each user")
def retrieve_posts_count_per_user(context):
    users = context["users"]
    records = {}
    for user in users:
        records[user.username] = len(user.posts)
    context["records"] = records
@then("I should get a list of records")
def check_records_list(context):
    records = context["records"]
    assert records is not None
@then("each record should include a username and the corresponding post count")
def check_username_with_count(context):
    records = context["records"]
    for username in records.keys():
        assert username
        assert records[username]

#2 Count usage of each tag
@given("the database has tags and post-tag associations")
def get_post_tag_details(context):
    stmt = (select(Tag, PostTag)
            .join(Tag, Tag.id == PostTag.tag_id)
            .join(Post, Post.id == PostTag.post_id)
            )
    result = session.execute(stmt)
    record = result.all()
    context["records"] = record

@given("posts have tags")
def get_posts_tags(context):
    records = context["records"]
    assert records is not None

@when("I count how many times each tag is used")
def retrieve_tag_count(context):
    records = context["records"]
    tag_usage = {}
    for tags,post_tag in records:
        tag_usage[tags.name] = tag_usage.get(tags.name, 0)+1
    context["tag_usage_list"] = tag_usage
    print(tag_usage)

@then("I should get a list of records")
def check_records_list(context):
    records = context["records"]
    assert isinstance(records, list)
    assert records is not None
    assert len(records) > 0

@then("each record should include the tag name and its usage count")
def tag_and_count(context):
    tag_usage_list = context["tag_usage_list"]
    for tag in tag_usage_list.keys():
        assert tag_usage_list[tag]
        assert tag
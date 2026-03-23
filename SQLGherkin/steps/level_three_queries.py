from pytest_bdd import scenario, given, when, then, parsers
from SQLServer_code import session, User, Profile, Post, Tag, PostTag
from sqlalchemy import select
from sympy.codegen.ast import continue_


@scenario("../feature/Level_three.feature","Get a user's profile bio")
def test_get_user_profile_bio():
    pass


@scenario("../feature/Level_three.feature","Get all posts for a specific user")
def test_get_posts_specific_user():
    pass

@scenario("../feature/Level_three.feature","Get all tags of a specific post")
def test_get_tags_specific_post():
    pass

@scenario("../feature/Level_three.feature","Get all posts with a specific tag")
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

#3 Get all tags of a specific post
@given(parsers.parse('a post "{title}" exists in the system'))
def get_post_exist(context, title):
    stmt = select(Post).where(Post.title == title)
    post = session.scalar(stmt)
    context["post"] = post
    assert post is not None

@given("the post has tags")
def post_has_tags(context):
    post_id = context["post"].id
    stmt = select(Tag).join(PostTag, Tag.id == PostTag.tag_id).where(PostTag.post_id == post_id)
    tags = session.scalars(stmt).all()
    assert len(tags) > 0

@when(parsers.parse('I retrieve all tags for the post "{title}"'))
def get_the_tags_by_post(context, title):
    post_id = context["post"].id
    stmt = select(Tag).join(PostTag, Tag.id == PostTag.tag_id).where(PostTag.post_id == post_id)
    tags = session.scalars(stmt).all()
    context["tags"] = tags
    assert context["tags"] is not None

@then("I should get a list of tags associated with the post")
def check_the_tags_list(context):
    tags = context["tags"]
    assert tags is not None
    assert isinstance(tags, list)
    assert len(tags) > 0

#4 Get all posts with a specific tag
@given(parsers.parse('a tag "{name}" exists in the system'))
def get_the_tag_details(context, name):
    stmt = select(Tag).where(Tag.name == name)
    tag = session.scalar(stmt)
    context["tag"] = tag
    assert tag is not None

@given("the tag is associated with posts")
def get_the_tag_post_details(context):
    tag_id = context["tag"].id
    stmt = select(Post).join(PostTag, PostTag.post_id == Post.id).where(PostTag.tag_id == tag_id)
    posts = session.scalars(stmt).all()
    context["posts"] = posts

@when(parsers.parse('I retrieve all posts with the tag "{name}"'))
def fetch_posts_by_tag(context, name):
    stmt = (select(Post)
            .join(PostTag, PostTag.post_id == Post.id)
            .join(Tag, Tag.id == PostTag.tag_id)
            .where(Tag.name == name))
    posts = session.scalars(stmt).all()
    context["posts"] = posts
    assert posts is not None

@then("I should get a list of posts")
def check_posts(context):
    posts = context["posts"]
    assert isinstance(posts, list)

@then(parsers.parse('each post should be associated with the tag "{name}"'))
def check_posts_consists_tag(context, name):
    posts = context["posts"]
    tag_id = context["tag"].id
    posts_id = []
    for post in posts:
        posts_id.append(post.id)
    stmt = select(PostTag).where(PostTag.tag_id == tag_id)
    post_tags = session.scalars(stmt).all()
    for post_tag in post_tags:
        assert post_tag.post_id in posts_id

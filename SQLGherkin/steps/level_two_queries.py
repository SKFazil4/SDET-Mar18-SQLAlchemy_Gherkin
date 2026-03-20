from pytest_bdd import scenario, given, when, then, parsers
from SQLServer_code import session, User, Profile, Post, Tag, PostTag
from sqlalchemy import func, literal, or_


@scenario("../feature/level_two.feature",'Get users whose username starts with "j"')
def test_get_users_by_letter():
    pass

@scenario("../feature/level_two.feature",'Get posts where title contains "AI"')
def test_get_post_by_title():
    pass

@scenario("../feature/level_two.feature",'Get tags with specific names')
def test_get_tag_by_specific_name():
    pass

#1 Get users whose username starts with "j"

@given("the database has user records")
def get_user_details(context):
    context["users"] = session.query(User.username)
@when(parsers.parse('I retrieve users whose username starts with "{letter}"'))
def get_user_by_username_letter(context, letter):
    context["result"] = context["users"].filter(func.lower(User.username).like(f"{letter}%")).all()
@then("I should get a list of users")
def check_users_count(context):
   assert len(context["result"]) > 0
@then(parsers.parse('each user\'s username should start with "{letter}"'))
def check_username_started_with_req_letter(context, letter):
    users = context["result"]
    for user in users:
        assert user.username.lower()[0] == letter


#2 Get posts where title contains "AI"
@given("the database has posts")
def get_posts_data(context):
    context["posts"] = session.query(Post)
@when(parsers.parse('I retrieve posts whose title contains "{title}"'))
def get_posts_by_title(context, title):
    context["result"] = context["posts"].filter((literal(' ') + Post.title + literal(' ')).like(f"% {title} %")).all()
@then("I should get a list of posts")
def check_posts_count(context):
    assert len(context["result"]) > 0
@then(parsers.parse('each post\'s title should include the word "{title}"'))
def check_if_title_exist(context, title):
    posts = context["result"]
    for post in posts:
        assert title in post.title

#3 Get tags with specific names
@given("the database has tags")
def get_the_tags(context):
    context["tags"] = session.query(Tag)

@when(parsers.parse('I retrieve tags with names "{first_tag}" or "{sec_tag}"'))
def get_tags_details_based_on_tag(context, first_tag, sec_tag):
    context["result"] = context["tags"].filter(
        or_(
            (literal(' ') + Tag.name + literal(' ')).like(f"% {first_tag} %"),
            (literal(' ') + Tag.name + literal(' ')).like(f"% {sec_tag} %")
        )
    ).all()

@then("I should get a list of tags")
def check_tag_count(context):
    assert len(context["result"]) > 0

@then(parsers.parse('each tag\'s name should be either "{first_tag}" or "{sec_tag}"'))
def check_tags_matching(context, first_tag, sec_tag):
    tags = context["result"]
    for tag in tags:
        assert (tag.name == first_tag) or (tag.name == sec_tag)

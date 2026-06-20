import db


def get_user(login):
    return db.query_one(
        "SELECT ID, user_login, user_pass, user_email, user_status "
        "FROM wp_users WHERE user_login=%s LIMIT 1",
        (login,),
    )


def touch_login(user_id):
    db.query(
        "UPDATE wp_usermeta SET meta_value=NOW() "
        "WHERE user_id=%s AND meta_key='last_login'",
        (user_id,),
    )


def recent_posts(limit=10):
    return db.query(
        "SELECT ID, post_title, post_status, post_date "
        "FROM wp_posts WHERE post_type='post' "
        "ORDER BY post_date DESC LIMIT %s",
        (limit,),
    )


def option(name, default=None):
    row = db.query_one(
        "SELECT option_value FROM wp_options WHERE option_name=%s", (name,)
    )
    return row["option_value"] if row else default

import pymysql
import pymysql.cursors

import config

_conn = None


def connect():
    return pymysql.connect(
        host=config.DB_HOST,
        port=config.DB_PORT,
        user=config.DB_USER,
        password=config.DB_PASSWORD,
        database=config.DB_NAME,
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True,
    )


def get_conn():
    # cheap single-process pool; gunicorn workers each keep their own handle
    global _conn
    if _conn is None or not _conn.open:
        _conn = connect()
    return _conn


def query(sql, args=None):
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute(sql, args or ())
        return cur.fetchall()


def query_one(sql, args=None):
    rows = query(sql, args)
    return rows[0] if rows else None

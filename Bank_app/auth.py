from db import cursor, db


def register(username, password):

    try:

        cursor.execute(
            "INSERT INTO users (username, password, balance) VALUES (%s, %s, %s)",
            (username, password, 1000)
        )

        db.commit()

        return True

    except:

        return False


def login(username, password):

    cursor.execute(
        "SELECT username, password, balance FROM users WHERE username=%s AND password=%s",
        (username, password)
    )

    user = cursor.fetchone()

    if user:

        return {
            "username": user[0],
            "password": user[1],
            "balance": user[2]
        }

    return None
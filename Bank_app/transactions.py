from db import cursor, db


def transfer_money(sender, receiver, amount):

    
    cursor.execute(
        "SELECT balance FROM users WHERE username=%s",
        (sender,)
    )

    sender_balance = cursor.fetchone()

    if not sender_balance:
        return False, "Sender not found"

    if sender_balance[0] < amount:
        return False, "Not enough money"

    
    cursor.execute(
        "UPDATE users SET balance = balance - %s WHERE username=%s",
        (amount, sender)
    )

    
    cursor.execute(
        "UPDATE users SET balance = balance + %s WHERE username=%s",
        (amount, receiver)
    )

    
    cursor.execute(
        "INSERT INTO transactions (sender, receiver, amount) VALUES (%s, %s, %s)",
        (sender, receiver, amount)
    )

    db.commit()

    return True, "Transfer successful"
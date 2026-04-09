from utils.db import get_db_connection

def find_user(username, password, role):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM users WHERE username=%s AND password=%s AND role=%s"
    cursor.execute(query, (username, password, role))
    user = cursor.fetchone()

    cursor.close()
    conn.close()

    return user
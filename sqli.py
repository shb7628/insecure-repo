import sqlite3

def insecure_login(username, password):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    # Vulnerable to SQL injection!
    # User input is concatenated directly into the query string.
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    
    try:
        cursor.execute(query)
        user = cursor.fetchone()
        
        if user:
            print(f"Login successful for user: {user[0]}")
        else:
            print("Invalid credentials.")
            
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        
    conn.close()

# Attacker-controlled input
# Injects ' OR 1=1 -- to bypass authentication.
# -- is a comment in SQL, which ignores the rest of the original query.
attacker_username = "admin' OR '1'='1' --"
attacker_password = "password" # Can be anything since it will be commented out

insecure_login(attacker_username, attacker_password)

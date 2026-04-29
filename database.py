import sqlite3

class Database:
    def __init__(self, db_name="database.db"):
        self.db_name = db_name
        with sqlite3.connect(self.db_name) as con:
            cursor = con.cursor()
            cursor.execute("""CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, user_id INTEGER UNIQUE, username TEXT UNIQUE)""")
            cursor.execute("""CREATE TABLE IF NOT EXISTS admins (id INTEGER PRIMARY KEY, admin_id INTEGER UNIQUE, username TEXT UNIQUE)""")
            cursor.execute("""CREATE TABLE IF NOT EXISTS movies (id INTEGER PRIMARY KEY, movie_code INTEGER UNIQUE, file_id TEXT, file_size TEXT)""")
            cursor.execute("""CREATE TABLE IF NOT EXISTS channels (id INTEGER, url TEXT, text TEXT)""")
    
    def add_user(self, user_id, username):
        with sqlite3.connect(self.db_name) as con:
            cursor = con.cursor()
            cursor.execute("INSERT OR REPLACE INTO users (user_id, username) VALUES (?, ?)", (user_id, username))
            con.commit()
        return True
    
    def add_movie(self, movie_code: int, file_id: str, file_size: int):
        with sqlite3.connect(self.db_name) as con:
            cursor = con.cursor()
            cursor.execute("INSERT OR IGNORE INTO movies (movie_code, file_id, file_size) VALUES (?, ?, ?)", (movie_code, file_id, file_size))
            con.commit()
        return True

    def add_admin(self, admin_id, username):
        with sqlite3.connect(self.db_name) as con:
            cursor = con.cursor()
            cursor.execute("INSERT OR REPLACE INTO admins (admin_id, username) VALUES (?, ?)", (admin_id, username))
            con.commit()
        return True
    
    def get_movie(self, movie_code):
        with sqlite3.connect(self.db_name) as con:
            con.row_factory = sqlite3.Row
            cursor = con.cursor()
            cursor.execute("SELECT * FROM movies WHERE movie_code = ?", (movie_code,))
            result = cursor.fetchone()
            return dict(result) if result else None
    
    def get_user(self, user_id):
        with sqlite3.connect(self.db_name) as con:
            con.row_factory = sqlite3.Row
            cursor = con.cursor()
            cursor.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
            result = cursor.fetchone()
            return dict(result) if result else None
    
    def get_users_count(self):
        with sqlite3.connect(self.db_name) as con:
            cursor = con.cursor()
            cursor.execute("SELECT COUNT(*) FROM users")
            result = cursor.fetchone()
            return result[0] if result else 0

    def get_admins_ids(self):
        with sqlite3.connect(self.db_name) as con:
            cursor = con.cursor()
            cursor.execute("SELECT admin_id FROM admins")
            result = cursor.fetchall()
            return [row[0] for row in result] if result else []

    def get_movies_codes(self):
        with sqlite3.connect(self.db_name) as con:
            cursor = con.cursor()
            cursor.execute("SELECT movie_code FROM movies")
            result = cursor.fetchall()
            return [row[0] for row in result] if result else []
    
    def get_channels(self):
        with sqlite3.connect(self.db_name) as con:
            con.row_factory = sqlite3.Row
            cursor = con.cursor()
            cursor.execute("SELECT * FROM channels")
            result = cursor.fetchall()
            return dict(result) if result else None

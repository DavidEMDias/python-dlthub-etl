import requests
import psycopg2
import os
from dotenv import load_dotenv

# Load the environment variables 
load_dotenv()

#Database Configuration as a dictionary
DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "dbname": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD")
}

def create_tables(conn):
    # Create tables users and posts if they don't exist
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                name TEXT,
                username TEXT,
                email TEXT,
                phone TEXT,
                website TEXT,
                city TEXT,
                company TEXT
            );
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS posts (
                id SERIAL PRIMARY KEY,
                user_id INTEGER REFERENCES users(id),
                title TEXT,
                body TEXT
            );
        """)
        conn.commit()

def fetch_data():
    # Fetching users and posts data from API
    users = requests.get("https://jsonplaceholder.typicode.com/users").json()
    posts = requests.get("https://jsonplaceholder.typicode.com/posts").json()
    return users, posts

def insert_users(conn, users):
    with conn.cursor() as cur:
        for user in users:
            cur.execute("""
                INSERT INTO users (id, name, username, email, phone, website, city, company)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (id) DO NOTHING;
                """,
                (
                    user["id"],
                    user["name"],
                    user["username"],
                    user["email"],
                    user["phone"],
                    user["website"],
                    user["address"]["city"],
                    user["company"]["name"]
                )
            )
    conn.commit()

def insert_posts(conn, posts):
    with conn.cursor() as cur:
        for post in posts:
            cur.execute("""
                INSERT INTO posts (id, user_id, title, body)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (id) DO NOTHING;
                """,
                (
                    post["id"],
                    post["userId"],
                    post["title"],
                    post["body"]
                )
            )
    conn.commit()


def main():
    print("Connecting to database...")
    # Used ** to unpack the dictionary
    conn = psycopg2.connect(**DB_CONFIG)
    create_tables(conn)

    print("Fetching API data...")
    users, posts = fetch_data() #Return users and posts

    print(f"Inserting {len(users)} users...")
    insert_users(conn, users)

    print("Inserting", len(posts), "posts...")
    insert_posts(conn, posts)

    conn.close()
    print("Data loaded with success!")

if __name__ == "__main__":
    main()
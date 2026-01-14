import pandas as pd
import psycopg2
import mysql.connector

print("Connecting to PostgreSQL...")

# ---------- PostgreSQL (SOURCE) ----------
pg_conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="source_db",
    user="postgres",
    password="fresh@12345"
)

query = "SELECT id, name, email, created_at FROM users;"
df = pd.read_sql(query, pg_conn)
pg_conn.close()

print("Data fetched from PostgreSQL:")
print(df)

print("Connecting to MySQL...")

# ---------- MySQL (TARGET) ----------
my_conn = mysql.connector.connect(
    host="localhost",
    port=3306,
    database="target_db",
    user="root",
    password="fresh@12345"
)

cursor = my_conn.cursor()

insert_sql = """
INSERT INTO users (id, name, email, created_at)
VALUES (%s, %s, %s, %s)
"""

for row in df.itertuples(index=False):
    cursor.execute(insert_sql, row)

my_conn.commit()
cursor.close()
my_conn.close()

print("✅ Data loaded into MySQL successfully")

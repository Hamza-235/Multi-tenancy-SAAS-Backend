import psycopg2
conn = psycopg2.connect(
    host = "localhost",
    database="saas_db",
    user = "saas_user",
    password = "password")

print("successfully connected")
conn.close()
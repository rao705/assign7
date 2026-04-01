import psycopg2

# connect to database
def connect_db():
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="student_db",
            user="postgres",
            password="ananya705"
        )
        print("Connected successfully")
        return conn
    except Exception as e:
        print("Error:", e)


# create table
def create_table(conn):
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            age INT
        );
    """)
    conn.commit()
    print("Table created")


# insert data
def insert_data(conn):
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO students (name, age) VALUES (%s, %s)",
        ("Ananya", 20)
    )
    conn.commit()
    print("Data inserted")


# fetch data
def fetch_data(conn):
    cur = conn.cursor()
    cur.execute("SELECT * FROM students")
    rows = cur.fetchall()

    print("Student Records:")
    for row in rows:
        print(row)


# main
conn = connect_db()

if conn:
    create_table(conn)
    insert_data(conn)
    fetch_data(conn)
    conn.close()
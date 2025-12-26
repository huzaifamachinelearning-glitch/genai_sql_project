import psycopg2

def get_connection():
    conn = psycopg2.connect(
        host="localhost",
        database="student_db",
        user="postgres",
        password="your_password"   # apna password yahan
    )
    return conn


def run_query(sql_query):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(sql_query)
        rows = cursor.fetchall()
        conn.close()
        return rows
    except Exception as e:
        conn.close()
        return str(e)

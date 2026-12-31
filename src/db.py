import os
from dotenv import load_dotenv
import psycopg

load_dotenv()


def get_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432")),
        dbname=os.getenv("POSTGRES_DB", "travel_logger"),
        user=os.getenv("POSTGRES_USER", "travel_user"),
        password=os.getenv("POSTGRES_PASSWORD", "change_me_local"),
    )


def list_tables() -> list[str]:
    sql = """
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = 'public'
        ORDER BY table_name;
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            return [row[0] for row in cur.fetchall()]

def list_trips():
    sql = """
        SELECT id, title, destination_label, start_date, end_date
        FROM trips
        ORDER BY ID;
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            return cur.fetchall()

def create_trip(title: str, destination_label: str, start_date=None, end_date=None) -> int:
    sql = """
        INSERT INTO trips (title, destination_label, start_date, end_date)
        VALUES (%s, %s, %s, %s)
        RETURNING id;
    """
    if end_date and start_date and end_date < start_date:
        raise RuntimeError("invalid dates")
    
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (title, destination_label, start_date, end_date))
            row = cur.fetchone()
            if row is None:
                raise RuntimeError("failed to enter trip")
            return row[0]


if __name__ == "__main__":
    print("Tables:", list_tables())
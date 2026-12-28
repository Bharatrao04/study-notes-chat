import psycopg

from app.config import DATABASE_URL


def get_connection():
    return psycopg.connect(DATABASE_URL)


def create_tables():
    with get_connection() as conn:
        conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
        conn.execute("""
            CREATE TABLE IF NOT EXISTS chunks (
                id SERIAL PRIMARY KEY,
                document TEXT NOT NULL,
                page INTEGER NOT NULL,
                content TEXT NOT NULL,
                embedding VECTOR(768) NOT NULL
            )
        """)


def save_chunks(document, chunks, vectors):
    with get_connection() as conn:
        conn.execute("DELETE FROM chunks WHERE document = %s", (document,))
        for chunk, vector in zip(chunks, vectors):
            conn.execute(
                "INSERT INTO chunks (document, page, content, embedding) "
                "VALUES (%s, %s, %s, %s::vector)",
                (document, chunk["page"], chunk["text"], str(vector)),
            )


def search_chunks(document, question_vector, limit=3):
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT page, content FROM chunks "
            "WHERE document = %s "
            "ORDER BY embedding <=> %s::vector "
            "LIMIT %s",
            (document, str(question_vector), limit),
        ).fetchall()

    return [{"page": page, "text": content} for page, content in rows]



def get_chunks(document):
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT page, content FROM chunks WHERE document = %s",
            (document,),
        ).fetchall()

    return [{"page": page, "text": content} for page, content in rows]



if __name__ == "__main__":
    create_tables()
    print("Table is ready")
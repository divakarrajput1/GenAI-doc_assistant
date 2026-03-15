from sentence_transformers import SentenceTransformer
from .models import DocumentChunk
from django.db import connection

# Load embedding model (384 dimensions)
model = SentenceTransformer("all-MiniLM-L6-v2")


def get_embedding(text):
    """
    Convert text into embedding vector
    """
    return model.encode(text).tolist()


def store_document_chunk(text):
    """
    Store text chunk and its embedding into PostgreSQL
    """

    vector = get_embedding(text)

    DocumentChunk.objects.create(
        content=text,
        embedding=vector
    )


def search_similar_chunks(query):
    """
    Find most similar document chunks using pgvector
    """

    query_embedding = get_embedding(query)

    # Convert list → pgvector format
    vector_str = "[" + ",".join(map(str, query_embedding)) + "]"

    with connection.cursor() as cursor:
        cursor.execute(
            """
            SELECT id, content
            FROM rag_documentchunk
            ORDER BY embedding <-> %s::vector
            LIMIT 5
            """,
            (vector_str,),
        )

        results = cursor.fetchall()

    return results
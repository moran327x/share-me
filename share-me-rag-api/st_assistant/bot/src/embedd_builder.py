from langchain_ollama import OllamaEmbeddings

embedder = OllamaEmbeddings(model="nomic-embed-text:latest")


def create_query_embeddings(query: str):
    """Return embedding vector for a query. (Not used in simple Chroma query path)."""
    return embedder.embed_query(query)


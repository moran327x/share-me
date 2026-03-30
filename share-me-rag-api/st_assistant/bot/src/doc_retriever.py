from vector_store import similarity_search


def retrieve_docs(query: str, top_k: int = 3) -> list:
    """Return top-k document chunks for the query."""
    return similarity_search(query, n_results=top_k)



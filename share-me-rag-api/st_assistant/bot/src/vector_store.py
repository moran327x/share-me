import chromadb
from chromadb.utils import embedding_functions

client = chromadb.Client()

COLLECTION_NAME = "baim_notes"
collection = client.get_or_create_collection(COLLECTION_NAME)


def reset_collection():
    global collection
    client.delete_collection(COLLECTION_NAME)
    collection = client.get_or_create_collection(COLLECTION_NAME)


def upsert_documents(docs: list):
    """docs: list of dicts {id,text,metadata}"""
    if not docs:
        return

    ids = [d["id"] for d in docs]
    texts = [d["text"] for d in docs]
    metadatas = [d.get("metadata", {}) for d in docs]

    collection.upsert(ids=ids, documents=texts, metadatas=metadatas)


def similarity_search(query: str, n_results: int = 4):
    response = collection.query(query_texts=[query], n_results=n_results)
    hits = []
    for i in range(len(response.get("ids", [[]])[0])):
        hits.append(
            {
                "id": response["ids"][0][i],
                "document": response["documents"][0][i],
                "metadata": response["metadatas"][0][i],
                "distance": None,
            }
        )
    return hits



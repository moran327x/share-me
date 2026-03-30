import os
from pathlib import Path
from langchain_community.document_loaders import TextLoader, PyPDFLoader


def load_document(file_path: str) -> dict:
    """Load content of a single file and return a document dict."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if path.suffix.lower() in [".txt", ".md"]:
        loader = TextLoader(str(path), encoding="utf-8")
        docs = loader.load()
        content = "\n".join([d.page_content for d in docs]) if docs else ""
    elif path.suffix.lower() == ".pdf":
        loader = PyPDFLoader(str(path))
        docs = loader.load()
        content = "\n".join([d.page_content for d in docs]) if docs else ""
    else:
        raise ValueError(f"Unsupported file type: {path.suffix}")

    return {
        "id": str(path.resolve()),
        "text": content,
        "metadata": {"source": str(path.resolve()), "name": path.name},
    }


def load_documents_from_folder(folder_path: str) -> list:
    """Load all .txt/.md/.pdf files from a folder into a document list."""
    folder = Path(folder_path)
    if not folder.is_dir():
        raise NotADirectoryError(f"Not a directory: {folder_path}")

    docs = []
    for file_path in sorted(folder.glob("**/*")):
        if file_path.suffix.lower() in [".txt", ".md", ".pdf"]:
            try:
                docs.append(load_document(str(file_path)))
            except Exception:
                continue
            
    return docs

print(load_documents_from_folder("C:\\Users\\User\\OneDrive\\Desktop\\BAIM-RAG\\data"))


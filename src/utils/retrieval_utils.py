from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.utils.model_utils import embedding_model

def document_loader(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()
    return text


def document_splitter(document, doc_type="others", chunk_size=200, chunk_overlap=50):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    chunks = text_splitter.create_documents(
        [document],
        metadatas=[{"type": doc_type}]
        )
    
    for i, chunk in enumerate(chunks):
        chunk.metadata["id"] = i

    return chunks

def upsert_document_chunks(collection, chunks):
    if not chunks:
        return

    collection.upsert(
        documents=[chunk.page_content for chunk in chunks],
        metadatas=[chunk.metadata for chunk in chunks],
        ids=[str(chunk.metadata["id"]) for chunk in chunks],
        embeddings=embedding_model.embed_documents([chunk.page_content for chunk in chunks])
    )

def similarity_search(collection, query, clean_text=False, top_k=3):
    query_embedding = embedding_model.embed_query(query)
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]

    if clean_text:
        cleaned_documents = "\n\n".join(documents)
        cleaned_metadata = "\n\n".join(str(metadata) for metadata in metadatas)
        return cleaned_documents, cleaned_metadata

    return documents, metadatas



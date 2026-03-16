import chromadb
import dotenv
from src.utils.retrieval_utils import document_loader, document_splitter, upsert_document_chunks

dotenv.load_dotenv()  

client = chromadb.PersistentClient(path="src/data/chroma_db")

finance_collection = client.get_or_create_collection("finance_collection")
technology_collection = client.get_or_create_collection("technology_collection")
hr_collection = client.get_or_create_collection("hr_collection")

finance_document = document_loader("src/data/finance_docs/finance_knowledge_base.txt")
technology_document = document_loader("src/data/tech_docs/tech_knowledge_base.txt")
hr_document = document_loader("src/data/hr_docs/hr_knowledge_base.txt")

finance_chunks = document_splitter(finance_document,"finance")
technology_chunks = document_splitter(technology_document,"technology")
hr_chunks = document_splitter(hr_document,"hr")


upsert_document_chunks(finance_collection, finance_chunks)
upsert_document_chunks(technology_collection, technology_chunks)
upsert_document_chunks(hr_collection, hr_chunks)

print("Documents have been successfully upserted into the ChromaDB collections.")
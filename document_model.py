# Example using MongoDB
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client['document_summarizer']
documents_collection = db['documents']

def save_document(filename, original_text, summary_text):
    doc = {
        "filename": filename,
        "original_text": original_text,
        "summary_text": summary_text
    }
    documents_collection.insert_one(doc)

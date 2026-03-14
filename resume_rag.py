
import os
import chromadb
from sentence_transformers import SentenceTransformer
from chunking import chunk_resume
from metadata_extractor import extract_metadata
import chromadb.config

model = SentenceTransformer("all-MiniLM-L6-v2")

chroma_client = chromadb.PersistentClient(path="vector_store")

collection = chroma_client.get_or_create_collection(
    name="resume_collection"
)

RESUME_FOLDER = "data/resumes"

def load_resumes():
    documents = []
    for file in os.listdir(RESUME_FOLDER):
        path = os.path.join(RESUME_FOLDER, file)
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
        documents.append((file, text))
    return documents

def build_vector_store():
    docs = load_resumes()
    for file_name, text in docs:
        chunks = chunk_resume(text)
        metadata = extract_metadata(text)

        for i, chunk in enumerate(chunks):
            embedding = model.encode(chunk).tolist()

            collection.add(
                embeddings=[embedding],
                documents=[chunk],
                metadatas=[{
                    "candidate": metadata["name"],
                    "skills": ",".join(metadata["skills"]),
                    "experience": metadata["experience_years"],
                    "education": metadata["education"],
                    "file": file_name
                }],
                ids=[f"{file_name}_{i}"]
            )

    print("Vector store created successfully")

if __name__ == "__main__":
    build_vector_store()

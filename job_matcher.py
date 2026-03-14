from http import client

import chromadb
from sentence_transformers import SentenceTransformer
import chromadb.config
import json

model = SentenceTransformer("all-MiniLM-L6-v2")
chroma_client = chromadb.PersistentClient(path="vector_store")
collection = chroma_client.get_collection("resume_collection")

def extract_keywords(text):
    keywords = ["python","java","machine learning","spring boot","aws","docker"]
    found = []
    for k in keywords:
        if k.lower() in text.lower():
            found.append(k)
    return found

def calculate_score(similarity, keyword_matches):
    semantic_score = similarity * 70
    keyword_score = len(keyword_matches) * 10
    total = min(100, semantic_score + keyword_score)
    return round(total)

def match_job(job_description, k=10):

    query_embedding = model.encode(job_description).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k
    )

    matches = []
    keywords = extract_keywords(job_description)

    for doc, meta, dist in zip(
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0]):

        similarity = 1 - dist
        skill_set = meta["skills"].split(",")

        keyword_matches = [
            s for s in skill_set if s in keywords
        ]

        score = calculate_score(similarity, keyword_matches)

        matches.append({
            "candidate_name": meta["candidate"],
            "resume_path": f"data/resumes/{meta['file']}",
            "match_score": score,
            "matched_skills": keyword_matches,
            "relevant_excerpts": doc[:200],
            "reasoning": f"Matched skills {keyword_matches} with semantic similarity {similarity:.2f}"
        })

    return matches

if __name__ == "__main__":

    jd = open("data/job_descriptions/jd_python_ml.txt").read()

    results = match_job(jd)

    output = {
        "job_description": jd,
        "top_matches": results
    }

print(json.dumps(output, indent=2))

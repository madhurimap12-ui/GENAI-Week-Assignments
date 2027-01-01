
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Locate the documents folder
BASE_DIR = Path(__file__).resolve().parent
DOCUMENTS_DIR = BASE_DIR / "documents"


def load_documents():
    documents = []

    for file_path in DOCUMENTS_DIR.glob("*.txt"):
        content = file_path.read_text(encoding="utf-8")

        documents.append({
            "source": file_path.name,
            "content": content
        })

    return documents


def retrieve_documents(query, top_k=2):

    documents = load_documents()

    if not documents:
        return []

    contents = [doc["content"] for doc in documents]

    # Convert documents and query into TF-IDF vectors
    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(
        contents + [query]
    )

    # Calculate similarity between query and documents
    query_vector = tfidf_matrix[-1]

    document_vectors = tfidf_matrix[:-1]

    similarities = cosine_similarity(
        query_vector,
        document_vectors
    ).flatten()

    # Select the most relevant documents
    ranked_indices = similarities.argsort()[::-1]

    results = []

    for index in ranked_indices[:top_k]:

        if similarities[index] > 0:

            results.append({
                "source": documents[index]["source"],
                "content": documents[index]["content"],
                "score": round(float(similarities[index]), 4)
            })

    return results


# Test the retriever independently
if __name__ == "__main__":

    question = "What is the borrowing period for library books?"

    retrieved = retrieve_documents(question)

    print("\nQUESTION:", question)

    print("\nRETRIEVED DOCUMENTS:")

    for doc in retrieved:
        print("\nSource:", doc["source"])
        print("Similarity Score:", doc["score"])
        print("Content:", doc["content"])

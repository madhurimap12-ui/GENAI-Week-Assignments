
from evaluation_questions import evaluation_questions
from retriever import retrieve_documents

print("=" * 75)
print("WEEK 18 - RAG RETRIEVAL SCORE MEASUREMENT")
print("=" * 75)

for question, expected_supported in evaluation_questions:
    results = retrieve_documents(question, top_k=2)

    if results:
        top_score = results[0]["score"]
        top_source = results[0]["source"]
    else:
        top_score = 0
        top_source = "No document retrieved"

    expected = "SUPPORTED" if expected_supported else "UNSUPPORTED"

    print(f"\nQuestion: {question}")
    print(f"Expected: {expected}")
    print(f"Top Score: {top_score}")
    print(f"Top Source: {top_source}")

print("\n" + "=" * 75)

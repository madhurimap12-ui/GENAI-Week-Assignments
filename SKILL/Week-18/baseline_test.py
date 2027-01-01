
from retriever import retrieve_documents

questions = [
    "What is the minimum attendance requirement?",
    "How many books can students borrow?",
    "What is the examination fee payment deadline?",
    "What is the hostel fee?",
    "Who is the university vice chancellor?"
]

for question in questions:

    print("\n" + "=" * 65)
    print("QUESTION:", question)

    results = retrieve_documents(question, top_k=2)

    if not results:
        print("No documents retrieved.")
        continue

    for doc in results:
        print("SOURCE:", doc["source"])
        print("SIMILARITY SCORE:", doc["score"])

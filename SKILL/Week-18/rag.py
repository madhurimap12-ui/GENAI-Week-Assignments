
from retriever import retrieve_documents


def build_context(query):

    # Retrieve relevant documents
    retrieved_docs = retrieve_documents(query, top_k=2)

    # Handle empty retrieval results
    if not retrieved_docs:
        return "", []

    context_parts = []

    # Construct context with source information
    for index, doc in enumerate(retrieved_docs, start=1):

        context_part = f"""
Source [{index}]: {doc['source']}

Content:
{doc['content']}
"""

        context_parts.append(context_part)

    # Combine all retrieved information
    context = "\n".join(context_parts)

    return context, retrieved_docs


# Test context construction
if __name__ == "__main__":

    question = "What is the borrowing period for library books?"

    context, sources = build_context(question)

    print("\nUSER QUESTION:")
    print(question)

    print("\nCONSTRUCTED CONTEXT:")
    print(context)

    print("\nSOURCE REFERENCES:")

    for index, doc in enumerate(sources, start=1):
        print(f"[{index}] {doc['source']}")


from rag import build_context
from evidence_checker import has_evidence

REFUSAL_MESSAGE = (
    "Sorry, I could not find sufficient information "
    "to answer your question from the available documents."
)


def answer_question(query):
    context, sources = build_context(query)

    if not sources:
        return REFUSAL_MESSAGE, []

    # Check whether the retrieved context contains evidence
    if not has_evidence(query, context):
        return REFUSAL_MESSAGE, []

    return context, sources


if __name__ == "__main__":
    question = input("Ask your question: ")

    answer, sources = answer_question(question)

    print("\nRESPONSE:")
    print(answer)

    if sources:
        print("\nSOURCE REFERENCES:")
        for doc in sources:
            print("-", doc["source"])

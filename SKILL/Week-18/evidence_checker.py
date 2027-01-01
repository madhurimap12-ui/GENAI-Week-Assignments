
import re

STOP_WORDS = {
    "what", "is", "the", "a", "an", "how",
    "can", "do", "does", "are", "for",
    "to", "of", "in", "on", "and",
    "should", "students", "who", "whom"
}


def extract_keywords(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    return {
        word for word in words
        if word not in STOP_WORDS and len(word) > 2
    }


def has_evidence(query, context):
    query_keywords = extract_keywords(query)
    context_keywords = extract_keywords(context)

    if not query_keywords:
        return False

    overlap = query_keywords.intersection(context_keywords)

    return len(overlap) >= 2

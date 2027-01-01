
# Week 18 - RAG Refusal Path Design

## Objective
Prevent the RAG system from answering questions
that are not supported by the available documents.

## Baseline Observation
- Supported questions: 9
- Unsupported questions: 6
- All questions returned at least one document.
- TF-IDF similarity scores overlap.

## Identified Limitation
Document retrieval does not guarantee that the
retrieved document contains the answer.

## Proposed Improvement
1. Retrieve relevant documents.
2. Inspect the retrieved context for answer evidence.
3. Generate an answer only when sufficient evidence exists.
4. Otherwise, return a refusal message.

## Expected Refusal Message
"Sorry, I could not find sufficient information
to answer your question from the available documents."

## Evaluation
Measure supported-question success and
unsupported-question refusal separately.


# Week 18 - RAG Evaluation Report
## Release v0.3

### 1. Objective
Implement a refusal mechanism to prevent the
RAG system from accepting unsupported questions.

### 2. Dataset
- Total questions: 15
- Supported questions: 9
- Unsupported questions: 6

### 3. Implementation
- TF-IDF document retrieval
- Top-2 document retrieval
- Keyword extraction
- Keyword-overlap evidence checking
- Refusal message for insufficient evidence

### 4. Evaluation Results

| Metric | Result |
|---|---:|
| Total questions | 15 |
| Correct predictions | 15 |
| False accepts | 0 |
| False refusals | 0 |
| Accuracy | 100% |

### 5. Observations
All 9 supported questions were accepted.
All 6 unsupported questions were refused.

### 6. Limitations
- Small evaluation dataset.
- Keyword overlap is not semantic verification.
- Synonyms and paraphrases may not match.
- Passing this dataset does not guarantee
  general reliability.

### 7. Conclusion
The initial refusal mechanism successfully
classified all 15 evaluation questions.

Further testing with larger and more diverse
datasets is required to establish reliability.

### Release
RAG Evaluation Report - v0.3
Status: Initial evaluation completed.

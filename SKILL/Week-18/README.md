
# Week 18 - RAG Refusal Path
## Release v0.3

### Project Objective
Implement a refusal mechanism in a Retrieval-Augmented
Generation (RAG) system to identify unsupported questions.

### Features
1. TF-IDF-based document retrieval.
2. Top-2 relevant document selection.
3. Keyword-based evidence checking.
4. Refusal response for insufficient evidence.
5. Evaluation using supported and unsupported questions.

### Project Structure
- `main.py` - Main application.
- `retriever.py` - Document retrieval.
- `rag.py` - Context construction.
- `evidence_checker.py` - Evidence checking.
- `evaluation_questions.py` - Evaluation dataset.
- `baseline_test.py` - Baseline retrieval testing.
- `measure_scores.py` - Retrieval score measurement.
- `evaluate_refusal.py` - Evaluation execution.
- `evaluation_report.md` - Evaluation results.
- `refusal_design.md` - Refusal design.
- `documents/` - Knowledge-base documents.

### Evaluation
- Total questions: 15
- Supported questions: 9
- Unsupported questions: 6
- Correct predictions: 15
- False accepts: 0
- False refusals: 0
- Accuracy: 100% on the evaluation dataset.

### Limitations
The current evidence checker uses keyword overlap.
It may not understand synonyms or semantic equivalence.
Further testing is required with larger datasets.

### Technologies
- Python
- Scikit-learn
- TF-IDF
- Cosine Similarity

### Release Information
Version: v0.3
Status: Initial refusal-path evaluation completed.

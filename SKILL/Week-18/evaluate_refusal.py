
from evaluation_questions import evaluation_questions
from main import answer_question, REFUSAL_MESSAGE

correct = 0
false_accepts = 0
false_refusals = 0

print("=" * 75)
print("WEEK 18 - REFUSAL PATH EVALUATION")
print("=" * 75)

for question, expected_supported in evaluation_questions:

    response, sources = answer_question(question)

    predicted_supported = response != REFUSAL_MESSAGE

    if predicted_supported == expected_supported:
        result = "PASS"
        correct += 1
    else:
        result = "FAIL"

        if predicted_supported:
            false_accepts += 1
        else:
            false_refusals += 1

    expected = "SUPPORTED" if expected_supported else "UNSUPPORTED"
    predicted = "SUPPORTED" if predicted_supported else "UNSUPPORTED"

    print(f"\nQuestion: {question}")
    print(f"Expected: {expected}")
    print(f"Predicted: {predicted}")
    print(f"Result: {result}")

total = len(evaluation_questions)

print("\n" + "=" * 75)
print("EVALUATION SUMMARY")
print("=" * 75)
print(f"Total questions: {total}")
print(f"Correct predictions: {correct}")
print(f"False accepts: {false_accepts}")
print(f"False refusals: {false_refusals}")
print(f"Accuracy: {(correct / total) * 100:.2f}%")

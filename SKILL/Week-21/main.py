
from pydantic import BaseModel, Field, ValidationError


class StudentAnswer(BaseModel):
    student_name: str = Field(min_length=2)
    department: str
    semester: int = Field(ge=1, le=8)
    eligible: bool


def validate_answer(data):
    """Validate model-like data and retry once with corrected data."""
    try:
        return StudentAnswer.model_validate(data)

    except ValidationError as error:
        print("Validation failed:")
        print(error)
        print("\nRetrying with corrected data...")

        corrected_data = {
            "student_name": "Anita",
            "department": "CSE",
            "semester": 5,
            "eligible": True
        }

        return StudentAnswer.model_validate(corrected_data)


def main():
    print("WEEK 21: PYDANTIC STRUCTURED OUTPUT")

    # Simulated LLM response with invalid semester.
    llm_response = {
        "student_name": "Anita",
        "department": "CSE",
        "semester": 10,
        "eligible": True
    }

    try:
        result = validate_answer(llm_response)

        print("\nValidated output:")
        print(result.model_dump())

    except ValidationError:
        print("Safe fallback: Unable to provide a verified student record.")


if __name__ == "__main__":
    main()

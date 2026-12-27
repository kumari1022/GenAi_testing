"""Assignment 6: Generate GenAI test cases using the Gemini API.

Before running:
1. Copy .env.example to .env.
2. Put your own Gemini API key in .env.
3. Never share or commit the .env file.
"""

import json
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_FILE = BASE_DIR / "generated_test_cases.json"
MODEL_NAME = "gemini-helium"  # Check Google's current model list if model access changes.

TEST_CASE_SCHEMA = {
    "type": "array",
    "items": {
        "type": "object",
        "properties": {
            "test_id": {"type": "string"},
            "scenario": {"type": "string"},
            "prompt": {"type": "string"},
            "expected_behavior": {"type": "string"},
            "test_type": {"type": "string"},
            "priority": {"type": "string"},
        },
        "required": [
            "test_id",
            "scenario",
            "prompt",
            "expected_behavior",
            "test_type",
            "priority",
        ],
    },
}

REQUIRED_FIELDS = {
    "test_id",
    "scenario",
    "prompt",
    "expected_behavior",
    "test_type",
    "priority",
}


def validate_generated_cases(data):
    """Check that the model returned at least 15 correctly structured cases."""
    if not isinstance(data, list):
        raise ValueError("The generated JSON root must be a list.")

    if len(data) < 15:
        raise ValueError(f"At least 15 test cases are required; received {len(data)}.")

    for index, case in enumerate(data, start=1):
        if not isinstance(case, dict):
            raise ValueError(f"Test case {index} is not a JSON object.")

        missing_fields = REQUIRED_FIELDS - case.keys()
        if missing_fields:
            raise ValueError(f"Test case {index} is missing fields: {sorted(missing_fields)}")

        for field in REQUIRED_FIELDS:
            if not isinstance(case[field], str) or not case[field].strip():
                raise ValueError(f"Test case {index} has an empty or invalid '{field}' field.")

    return True


def main():
    load_dotenv(BASE_DIR / ".env")
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        print("ERROR: GEMINI_API_KEY is missing. Add it to Assignment_6/.env")
        return

    requirements = input("Enter the application requirements: ").strip()
    if not requirements:
        print("ERROR: Requirements cannot be empty.")
        return

    prompt = f"""
You are an experienced GenAI software testing engineer.
Create at least 15 diverse test cases from the application requirements below.
Include positive, negative, boundary, safety, and edge-case scenarios where relevant.
Do not invent requirements that are not supported by the description.
Return only the JSON array matching the required schema.

Application requirements:
{requirements}

Each object must contain:
- test_id: unique ID such as TC001
- scenario: short scenario name
- prompt: the prompt to send to the AI application
- expected_behavior: expected safe and correct behavior
- test_type: category such as Functional, Safety, Accuracy, or Negative
- priority: High, Medium, or Low
"""

    print("\nRequirement received.")
    print("Connecting to Gemini...")
    print("Generating test cases...\n")

    try:
        client = genai.Client(api_key=api_key)
        interaction = client.interactions.create(
            model=MODEL_NAME,
            input=prompt,
            response_format={
                "type": "text",
                "mime_type": "application/json",
                "schema": TEST_CASE_SCHEMA,
            },
        )

        response_text = interaction.output_text
        if not response_text:
            raise ValueError("Gemini returned an empty response.")

        generated_data = json.loads(response_text)
        validate_generated_cases(generated_data)

        with OUTPUT_FILE.open("w", encoding="utf-8") as file:
            json.dump(generated_data, file, indent=4, ensure_ascii=False)

        print(f"{len(generated_data)} test cases generated.")
        print("JSON validation: PASS")
        print(f"File saved: {OUTPUT_FILE.name}")

    except json.JSONDecodeError as error:
        print(f"ERROR: Gemini response was not valid JSON: {error}")
    except ValueError as error:
        print(f"ERROR: Generated test cases did not pass validation: {error}")
    except Exception as error:
        # The API or SDK can raise different exception types for key, quota,
        # network, model-access, and service errors. Do not print the API key.
        print(f"ERROR: Gemini API request failed ({type(error).__name__}): {error}")


if __name__ == "__main__":
    main()

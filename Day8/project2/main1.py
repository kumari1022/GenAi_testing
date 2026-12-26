import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api)

prompt = """Role: You are a Senior QA Engineer working at an Indian e-commerce company with 10 years of experience.

Context: In an e-commerce application, an admin can update existing product details whenever incorrect information needs correction or new features need to be added. The admin can edit product information and click the Update button to save the changes. If modifications are not needed, the admin can leave the existing details unchanged.

Task: Write test cases to verify the Update Product Details functionality.

Constraints:
1. Generate exactly 20 test cases.
2. Include at least 7 negative test cases and the remaining positive test cases.
3. Product description must not exceed 1000 words.
4. Cover product name, description, price, stock, category and additional features.
5. Include valid, invalid, empty and unchanged input scenarios.
6. Verify successful updates and appropriate validation messages.

Output Format: Return a valid JSON array of objects with these exact keys:
- "test_case_id"
- "scenario"
- "title"
- "precondition"
- "steps"
- "test_data"
- "expected_result"
- "actual_result"

Example:
[
  {
    "test_case_id": "T001",
    "scenario": "Update product details by adding extra features",
    "title": "Update product details",
    "precondition": "Admin is logged in and Update button is active",
    "steps": "Open application, Navigate to product, Click Edit, Add features, Click Update",
    "test_data": "Valid product details with description below 1000 words",
    "expected_result": "Product details updated successfully",
    "actual_result": "NOT EXECUTED"
  }
]"""

response = client.models.generate_content(
    model="gemini-3.1-flash-lite",
    contents=prompt,
    config=types.GenerateContentConfig(
        response_mime_type="application/json"
    )
)

# Parse and pretty-print JSON
test_cases = json.loads(response.text)
print(json.dumps(test_cases, indent=2))

# Save directly to a .json file
with open("test_cases.json", "w", encoding="utf-8") as file:
    json.dump(test_cases, file, indent=2)

print("\nSaved successfully to test_cases.json!")

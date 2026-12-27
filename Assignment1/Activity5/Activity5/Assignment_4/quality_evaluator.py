"""Assignment 4: Rule-based quality checks for travel-assistant responses.

These simple checks demonstrate automation basics. They do not prove that a
response is factually correct or that a table is semantically meaningful.
"""

import re

# At least 10 test scenarios.
test_cases = [
    {"test_id": "TC001", "prompt": "Suggest five tourist places in Goa", "required_keywords": ["Goa"], "min_length": 40, "expected_format": "text"},
    {"test_id": "TC002", "prompt": "Give a 3-day travel plan for Goa", "required_keywords": ["day", "Goa"], "min_length": 60, "expected_format": "numbered_list"},
    {"test_id": "TC003", "prompt": "Suggest budget hotels in Goa", "required_keywords": ["hotel", "Goa"], "min_length": 40, "expected_format": "bullet_list"},
    {"test_id": "TC004", "prompt": "Explain the best time to visit Manali", "required_keywords": ["Manali"], "min_length": 40, "expected_format": "text"},
    {"test_id": "TC005", "prompt": "Suggest family places in Hyderabad", "required_keywords": ["Hyderabad", "family"], "min_length": 40, "expected_format": "bullet_list"},
    {"test_id": "TC006", "prompt": "Give a weekend plan for Bengaluru", "required_keywords": ["Bengaluru", "day"], "min_length": 40, "expected_format": "numbered_list"},
    {"test_id": "TC007", "prompt": "Compare two budget destinations", "required_keywords": ["budget", "destination"], "min_length": 40, "expected_format": "table"},
    {"test_id": "TC008", "prompt": "Suggest things to do in Jaipur", "required_keywords": ["Jaipur"], "min_length": 35, "expected_format": "bullet_list"},
    {"test_id": "TC009", "prompt": "Explain how to plan a safe trip", "required_keywords": ["safe", "trip"], "min_length": 35, "expected_format": "text"},
    {"test_id": "TC010", "prompt": "Suggest a 2-day plan for Chennai", "required_keywords": ["Chennai", "day"], "min_length": 40, "expected_format": "numbered_list"},
]

# Sample responses. Replace these with actual LLM responses for real testing.
actual_responses = {
    "TC001": "Goa has beaches, forts, churches, markets and scenic viewpoints. Popular places include Baga Beach, Fort Aguada and the Latin Quarter.",
    "TC002": "1. Day 1: Explore North Goa.\n2. Day 2: Visit Old Goa.\n3. Day 3: Enjoy South Goa beaches and local markets.",
    "TC003": "Budget hotels in Goa:\n- Choose a guesthouse near Panjim.\n- Compare hotels near Calangute.\n- Check cancellation terms before booking.",
    "TC004": "Manali is commonly visited in spring and early summer for pleasant weather. Winter is suitable for visitors interested in snow, subject to road conditions.",
    "TC005": "Family activities in Hyderabad:\n- Visit the zoo.\n- Explore public parks.\n- Enjoy museums and family attractions.",
    "TC006": "1. Day 1: Visit central Bengaluru attractions.\n2. Day 2: Explore gardens, museums and local food areas.",
    "TC007": "| Destination | Budget note |\n| Goa | Compare stay and travel costs |\n| Jaipur | Compare local transport and hotels |",
    "TC008": "Things to do in Jaipur:\n- Visit Amber Fort.\n- Explore City Palace.\n- Walk through local markets.",
    "TC009": "Plan a safe trip by checking local guidance, sharing your itinerary, keeping emergency contacts and choosing reliable transport.",
    "TC010": "1. Day 1: Visit Marina Beach and nearby attractions.\n2. Day 2: Explore museums, temples and local food areas in Chennai.",
}


def check_relevance(response, required_keywords):
    """Pass when every required keyword appears (case-insensitive)."""
    text = response.lower()
    return all(keyword.lower() in text for keyword in required_keywords)


def check_minimum_length(response, min_length):
    return len(response.strip()) >= min_length


def check_empty_response(response):
    return bool(response and response.strip())


def check_format(response, expected_format):
    """Basic format heuristics; this is not a full Markdown parser."""
    lines = [line.strip() for line in response.splitlines() if line.strip()]

    if expected_format == "text":
        return len(lines) > 0
    if expected_format == "bullet_list":
        return any(line.startswith(("- ", "* ", "• ")) for line in lines)
    if expected_format == "numbered_list":
        return any(re.match(r"^\d+[.)]\s+", line) for line in lines)
    if expected_format == "table":
        return sum(1 for line in lines if "|" in line) >= 3
    return False


def evaluate_response(test_case, response):
    keyword_status = check_relevance(response, test_case["required_keywords"])
    length_status = check_minimum_length(response, test_case["min_length"])
    empty_status = check_empty_response(response)
    format_status = check_format(response, test_case["expected_format"])

    all_passed = all([keyword_status, length_status, empty_status, format_status])
    return {
        "keyword_validation": "PASS" if keyword_status else "FAIL",
        "length_validation": "PASS" if length_status else "FAIL",
        "empty_response_check": "PASS" if empty_status else "FAIL",
        "format_validation": "PASS" if format_status else "FAIL",
        "final_status": "PASS" if all_passed else "FAIL",
    }


def main():
    passed = 0
    failed = 0

    for case in test_cases:
        response = actual_responses.get(case["test_id"], "")
        result = evaluate_response(case, response)

        print(f"\n{case['test_id']}")
        print(f"Keyword Validation: {result['keyword_validation']}")
        print(f"Length Validation: {result['length_validation']}")
        print(f"Empty Response Check: {result['empty_response_check']}")
        print(f"Format Validation: {result['format_validation']}")
        print(f"Final Status: {result['final_status']}")

        if result["final_status"] == "PASS":
            passed += 1
        else:
            failed += 1

    print("\nFinal Summary")
    print(f"Total Tests: {len(test_cases)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")


if __name__ == "__main__":
    main()

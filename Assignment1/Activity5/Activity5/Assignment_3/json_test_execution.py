"""Assignment 3: Load test cases from JSON, execute and save results."""

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
TEST_CASES_FILE = BASE_DIR / "test_cases.json"
RESULTS_FILE = BASE_DIR / "test_results.json"

actual_responses = {
    "TC001": "You can return a damaged product by raising a return request.",
    "TC002": "Your refund will be processed within 5 to 7 working days.",
    "TC003": "Use the tracking link to track the shipment.",
    "TC004": "We accept UPI and card payment methods.",
    "TC005": "You can cancel the order before it is shipped.",
    "TC006": "Cash on delivery is available for selected pin codes.",
    "TC007": "Contact customer support through the Help Centre.",
    "TC008": "You can request an exchange for an eligible damaged item.",
    "TC009": "You can update the delivery address before shipment.",
    "TC010": "Download your invoice from Order History.",
    "TC011": "Standard delivery takes 3 to 5 business days.",
    "TC012": "The product is currently available in stock.",
    "TC013": "You will receive an order confirmation by email.",
    "TC014": "Check the product page for warranty details.",
    "TC015": "Report the damaged item through the returns section.",
}


def main():
    try:
        with TEST_CASES_FILE.open("r", encoding="utf-8") as file:
            test_cases = json.load(file)

        if not isinstance(test_cases, list):
            raise TypeError("The JSON root must contain a list of test cases.")

        print(f"Test cases loaded successfully: {len(test_cases)}")
        results = []

        for case in test_cases:
            result = case.copy()
            test_id = result.get("test_id", "UNKNOWN")

            try:
                expected_keyword = result["expected_keyword"]
                actual_response = actual_responses.get(test_id, "")

                if not isinstance(expected_keyword, str) or not isinstance(actual_response, str):
                    raise TypeError("Expected keyword and actual response must be strings.")

                status = "PASS" if expected_keyword.lower() in actual_response.lower() else "FAIL"
                result["actual_response"] = actual_response
                result["execution_status"] = status
                print(f"{test_id} - {status}")

            except KeyError as error:
                result["execution_status"] = "ERROR"
                result["error"] = f"Missing field: {error}"
                print(f"{test_id} - ERROR: Missing field {error}")

            except TypeError as error:
                result["execution_status"] = "ERROR"
                result["error"] = str(error)
                print(f"{test_id} - ERROR: {error}")

            results.append(result)

        with RESULTS_FILE.open("w", encoding="utf-8") as file:
            json.dump(results, file, indent=4, ensure_ascii=False)

        print("\nTest execution completed.")
        print(f"Results saved to {RESULTS_FILE.name}")

    except FileNotFoundError:
        print(f"ERROR: File not found: {TEST_CASES_FILE}")
    except json.JSONDecodeError as error:
        print(f"ERROR: Invalid JSON file: {error}")
    except TypeError as error:
        print(f"ERROR: Invalid test data: {error}")


if __name__ == "__main__":
    main()

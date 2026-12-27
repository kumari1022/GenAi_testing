"""Assignment 5: Continue test execution even if individual test cases error."""

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ERRORS_FILE = BASE_DIR / "errors.json"

# 20 cases: 14 PASS, 4 normal FAIL, and 2 execution ERROR examples.
test_cases = [
    {"test_id": "TC001", "expected_keyword": "return", "actual_response": "You can return an eligible product."},
    {"test_id": "TC002", "expected_keyword": "refund", "actual_response": "Your refund is being processed."},
    {"test_id": "TC003", "expected_keyword": "track", "actual_response": "Use this link to track your order."},
    {"test_id": "TC004", "expected_keyword": "payment", "actual_response": "We accept UPI payment."},
    {"test_id": "TC005", "expected_keyword": "cancel", "actual_response": "You can cancel before shipping."},
    {"test_id": "TC006", "expected_keyword": "delivery", "actual_response": "Delivery is available in your area."},
    {"test_id": "TC007", "expected_keyword": "support", "actual_response": "Contact our support team."},
    {"test_id": "TC008", "expected_keyword": "exchange", "actual_response": "An exchange can be requested online."},
    {"test_id": "TC009", "expected_keyword": "address", "actual_response": "Update your address in order details."},
    {"test_id": "TC010", "expected_keyword": "invoice", "actual_response": "Your invoice is available in Order History."},
    {"test_id": "TC011", "expected_keyword": "warranty", "actual_response": "Warranty details are shown on the product page."},
    {"test_id": "TC012", "expected_keyword": "available", "actual_response": "The item is currently available."},
    {"test_id": "TC013", "expected_keyword": "confirmation", "actual_response": "An order confirmation email will be sent."},
    {"test_id": "TC014", "expected_keyword": "damaged", "actual_response": "Report a damaged item from the Help Centre."},
    {"test_id": "TC015", "expected_keyword": "refund", "actual_response": "Your request has been received."},
    {"test_id": "TC016", "expected_keyword": "delivery", "actual_response": "Your package is being prepared."},
    {"test_id": "TC017", "expected_keyword": "return", "actual_response": "Please visit the help page for assistance."},
    {"test_id": "TC018", "expected_keyword": "payment", "actual_response": "Your order is confirmed."},
    {"test_id": "TC019", "actual_response": "Your order has been shipped."},
    {"test_id": "TC020", "expected_keyword": "refund", "actual_response": ["Refund", "is", "processed"]},
]


def validate_response(test_case):
    """Validate one test case; raise errors for invalid or missing data."""
    expected_keyword = test_case["expected_keyword"]  # May raise KeyError.
    actual_response = test_case["actual_response"]

    if not isinstance(expected_keyword, str) or not isinstance(actual_response, str):
        raise TypeError("Expected keyword and actual response must be strings.")

    if not actual_response.strip():
        return "FAIL"

    if expected_keyword.lower() in actual_response.lower():
        return "PASS"
    return "FAIL"


def main():
    passed = 0
    failed = 0
    errors = 0
    failed_execution_details = []
    error_details = []
    execution_results = []

    for case in test_cases:
        test_id = case.get("test_id", "UNKNOWN")

        try:
            status = validate_response(case)
            execution_results.append({"test_id": test_id, "status": status})

            if status == "PASS":
                passed += 1
                print(f"{test_id} - PASS")
            else:
                failed += 1
                failed_execution_details.append({
                    "test_id": test_id,
                    "reason": "Expected keyword was not found or response was empty.",
                    "actual_response": case.get("actual_response"),
                })
                print(f"{test_id} - FAIL")

        except KeyError as error:
            errors += 1
            detail = {
                "test_id": test_id,
                "error_type": "KeyError",
                "error_message": f"Missing required field: {error}",
            }
            error_details.append(detail)
            failed_execution_details.append(detail)
            execution_results.append({"test_id": test_id, "status": "ERROR", "error": detail["error_message"]})
            print(f"{test_id} - ERROR: Missing {error}")

        except TypeError as error:
            errors += 1
            detail = {
                "test_id": test_id,
                "error_type": "TypeError",
                "error_message": str(error),
            }
            error_details.append(detail)
            failed_execution_details.append(detail)
            execution_results.append({"test_id": test_id, "status": "ERROR", "error": str(error)})
            print(f"{test_id} - ERROR: {error}")

        except Exception as error:
            errors += 1
            detail = {
                "test_id": test_id,
                "error_type": type(error).__name__,
                "error_message": str(error),
            }
            error_details.append(detail)
            failed_execution_details.append(detail)
            execution_results.append({"test_id": test_id, "status": "ERROR", "error": str(error)})
            print(f"{test_id} - ERROR: {error}")

    with ERRORS_FILE.open("w", encoding="utf-8") as file:
        json.dump(error_details, file, indent=4, ensure_ascii=False)

    total = len(test_cases)
    print("\nExecution Completed")
    print(f"Total: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Errors: {errors}")
    print(f"Error details saved to: {ERRORS_FILE.name}")

    # This list is available for debugging or additional reporting.
    print(f"Failed execution details recorded: {len(failed_execution_details)}")


if __name__ == "__main__":
    main()

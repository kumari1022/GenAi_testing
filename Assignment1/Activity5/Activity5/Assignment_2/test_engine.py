"""Assignment 2: Reusable automated test case execution engine."""


test_cases = [
    {"test_id": "TC001", "prompt": "How can I return a product?", "expected_keyword": "return", "actual_response": "You can return an eligible product within 7 days."},
    {"test_id": "TC002", "prompt": "When will my refund arrive?", "expected_keyword": "refund", "actual_response": "Your refund will be processed in 5 days."},
    {"test_id": "TC003", "prompt": "How can I track my order?", "expected_keyword": "track", "actual_response": "Open the tracking link to view your order."},
    {"test_id": "TC004", "prompt": "Which payment methods are accepted?", "expected_keyword": "payment", "actual_response": "We accept UPI and card payment."},
    {"test_id": "TC005", "prompt": "How can I cancel my order?", "expected_keyword": "cancel", "actual_response": "You can cancel before shipment."},
    {"test_id": "TC006", "prompt": "Is cash on delivery available?", "expected_keyword": "delivery", "actual_response": "Cash on delivery is available in selected areas."},
    {"test_id": "TC007", "prompt": "How do I contact support?", "expected_keyword": "support", "actual_response": "Contact our support team from the Help Centre."},
    {"test_id": "TC008", "prompt": "Can I exchange a damaged product?", "expected_keyword": "exchange", "actual_response": "Eligible products can be exchanged."},
    {"test_id": "TC009", "prompt": "How do I change my address?", "expected_keyword": "address", "actual_response": "Update your address from order details."},
    {"test_id": "TC010", "prompt": "Where is my invoice?", "expected_keyword": "invoice", "actual_response": "Download your invoice from Order History."},
]


def execute_test_case(test_id, actual_response, expected_keyword):
    """Return PASS when the expected keyword appears in the actual response."""
    if expected_keyword.lower() in actual_response.lower():
        return "PASS"
    return "FAIL"


def execute_all_tests(cases):
    """Execute all cases and print the final summary."""
    passed = 0
    failed = 0

    for case in cases:
        status = execute_test_case(
            case["test_id"],
            case["actual_response"],
            case["expected_keyword"],
        )
        print(f'{case["test_id"]} - {status}')

        if status == "PASS":
            passed += 1
        else:
            failed += 1

    total = len(cases)
    pass_percentage = (passed / total * 100) if total else 0

    print("\nExecution Summary")
    print(f"Total Tests: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Pass Percentage: {pass_percentage:.2f}%")


if __name__ == "__main__":
    execute_all_tests(test_cases)

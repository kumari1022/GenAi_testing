"""Assignment 1: Validate sample chatbot responses using expected keywords."""

test_cases = [
    {"test_id": "TC001", "question": "How can I return a product?"},
    {"test_id": "TC002", "question": "When will my refund arrive?"},
    {"test_id": "TC003", "question": "How can I track my order?"},
    {"test_id": "TC004", "question": "Which payment methods are accepted?"},
    {"test_id": "TC005", "question": "How can I cancel my order?"},
    {"test_id": "TC006", "question": "Is cash on delivery available?"},
    {"test_id": "TC007", "question": "How do I contact customer support?"},
    {"test_id": "TC008", "question": "Can I exchange a damaged product?"},
    {"test_id": "TC009", "question": "How can I update my delivery address?"},
    {"test_id": "TC010", "question": "Where can I download my invoice?"},
]


expected_keywords = {
    "TC001": "return",
    "TC002": "refund",
    "TC003": "track",
    "TC004": "payment",
    "TC005": "cancel",
    "TC006": "delivery",
    "TC007": "support",
    "TC008": "exchange",
    "TC009": "address",
    "TC010": "invoice",
}


actual_responses = {
    "TC001": "You can return an eligible product within 7 days of delivery.",
    "TC002": "Your refund is usually processed within 5 to 7 business days.",
    "TC003": "Use the tracking link to track your order.",
    "TC004": "We accept UPI, cards and net banking as payment methods.",
    "TC005": "Your order can be cancelled before it is shipped.",
    "TC006": "Cash on delivery is available for selected delivery locations.",
    "TC007": "Contact our support team through the Help Centre.",
    "TC008": "You can request an exchange for an eligible damaged product.",
    "TC009": "Update your delivery address from the order details page.",
    "TC010": "Open Order History to download your invoice.",
}

passed = 0
failed = 0

for test_case in test_cases:
    test_id = test_case["test_id"]
    expected_keyword = expected_keywords[test_id].lower()
    actual_response = actual_responses[test_id]

    if expected_keyword in actual_response.lower():
        print(f"{test_id} - PASS")
        passed += 1
    else:
        print(f"{test_id} - FAIL")
        failed += 1

print("\nExecution Summary")
print(f"Total Test Cases: {len(test_cases)}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")

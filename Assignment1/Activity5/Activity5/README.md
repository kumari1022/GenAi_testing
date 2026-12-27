# Activity 5 – GenAI Testing with Python

This folder contains runnable starter solutions for all 7 assignments. The first five assignments and Assignment 7 use Python's standard library. Assignment 6 calls the Gemini API and needs your own API key.

> **Important:** Assignments 1–5 use sample chatbot responses stored in Python dictionaries. They demonstrate test automation logic; they are not connected to a real shopping chatbot/API. Replace the sample responses with actual application responses when your test application/API is available.

## 1. Project structure

```text
GenAI_Testing/
│
├── Assignment_1/
│   └── response_validation.py
├── Assignment_2/
│   └── test_engine.py
├── Assignment_3/
│   ├── test_cases.json
│   ├── json_test_execution.py
│   └── test_results.json       # generated when you run the script
├── Assignment_4/
│   └── quality_evaluator.py
├── Assignment_5/
│   ├── exception_testing.py
│   └── errors.json             # generated when you run the script
├── Assignment_6/
│   ├── .env.example
│   ├── .gitignore
│   └── test_generator.py
├── Assignment_7/
│   ├── prompt_library.json
│   └── prompt_library.py
├── requirements.txt
└── .gitignore
```

## 2. Windows PowerShell setup commands

Download and extract the project ZIP. Open PowerShell in the extracted `Activity_5_GenAI_Testing` folder.

```powershell
# Confirm that Python is available
python --version

# Create a virtual environment in the project folder
python -m venv .venv

# Activate the virtual environment in PowerShell
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install the two packages used by Assignment 6
python -m pip install --upgrade pip
pip install -r requirements.txt
```

When the environment is active, PowerShell usually shows `(.venv)` at the start of the prompt.

If PowerShell blocks activation, use this command for the current terminal session, then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

You can also run a script without activating the environment by using `.\.venv\Scripts\python.exe` instead of `python`.

## 3. Assignment 1 – AI Chatbot Response Validation

**File:** `Assignment_1/response_validation.py`

**What it does:** Stores 10 questions in a list, expected keywords in a dictionary, and sample chatbot responses in another dictionary. A loop checks whether each expected keyword appears in its response.

**Run:**

```powershell
python .\Assignment_1\response_validation.py
```

**Expected sample summary:**

```text
Execution Summary
Total Test Cases: 10
Passed: 10
Failed: 0
```

Try changing one response so it does not contain its expected keyword. That test should become `FAIL`.

## 4. Assignment 2 – Automated Test Case Execution Engine

**File:** `Assignment_2/test_engine.py`

**What it does:** Uses a reusable `execute_test_case()` function to return PASS or FAIL. `execute_all_tests()` runs all 10 dictionaries and calculates the pass percentage.

**Run:**

```powershell
python .\Assignment_2\test_engine.py
```

**Expected sample summary:**

```text
Execution Summary
Total Tests: 10
Passed: 10
Failed: 0
Pass Percentage: 100.00%
```

## 5. Assignment 3 – JSON-Based Test Case Management

**Files:**

- `Assignment_3/test_cases.json` – 15 test cases and their expected fields.
- `Assignment_3/json_test_execution.py` – loads, executes and validates the test cases.
- `Assignment_3/test_results.json` – created by the script to store actual responses and execution statuses.

**Run:**

```powershell
python .\Assignment_3\json_test_execution.py
```

**Expected sample output:**

```text
Test cases loaded successfully: 15
...
Test execution completed.
Results saved to test_results.json
```

The script handles a missing JSON file, malformed JSON, missing fields and invalid field types. To practise exception handling, temporarily rename `test_cases.json`, run the script, and then restore the filename.

## 6. Assignment 4 – LLM Response Quality Evaluator

**File:** `Assignment_4/quality_evaluator.py`

**What it checks:**

1. Required keywords are present.
2. Response length meets the minimum.
3. Response is not empty.
4. Basic requested format is present (text, bullet list, numbered list or table).

**Run:**

```powershell
python .\Assignment_4\quality_evaluator.py
```

The example data is designed to pass all 10 checks. Change one actual response to an empty string or remove a required keyword to see a failure.

**Testing limitation:** These are simple rule-based checks. They do not prove factual correctness, usefulness, or semantic relevance. The format checks are lightweight text heuristics, not a full Markdown parser.

## 7. Assignment 5 – Exception Handling During Test Execution

**File:** `Assignment_5/exception_testing.py`

**What it demonstrates:** 20 test cases are executed in a loop. The sample set contains 14 PASS cases, 4 ordinary FAIL cases, and 2 ERROR cases. One error has a missing `expected_keyword` field (`KeyError`); another has a list where a string response is expected (`TypeError`). The loop continues after both errors.

**Run:**

```powershell
python .\Assignment_5\exception_testing.py
```

**Expected sample summary:**

```text
Execution Completed
Total: 20
Passed: 14
Failed: 4
Errors: 2
Error details saved to: errors.json
```

`errors.json` is generated inside `Assignment_5`. A FAIL means the test ran but the expected keyword was not found. An ERROR means the test could not be completed because the test data or execution caused an exception.

## 8. Assignment 6 – LLM-Based Test Case Generator using Gemini

**Files:**

- `Assignment_6/test_generator.py`
- `Assignment_6/.env.example` – example environment-variable file; contains no real secret.
- `Assignment_6/.gitignore` – excludes `.env` from Git.
- `Assignment_6/generated_test_cases.json` – created after a successful API response and validation.

### Step 1: Get a Gemini API key

Create or copy an API key from [Google AI Studio API keys](https://aistudio.google.com/apikey).

### Step 2: Create your private `.env` file

From the project root run:

```powershell
Copy-Item .\Assignment_6\.env.example .\Assignment_6\.env
notepad .\Assignment_6\.env
```

Replace the placeholder with your own key, keeping this exact format (do not add spaces around `=`):

```text
GEMINI_API_KEY=your_actual_api_key_here
```

Save and close Notepad. Do not paste the key into chat, screenshots, source code, or GitHub. The `.gitignore` file excludes `.env`.

### Step 3: Run the generator

From the project root:

```powershell
python .\Assignment_6\test_generator.py
```

When it asks for requirements, paste this assignment's sample requirement:

```text
Develop an AI-powered fitness assistant that provides workout recommendations, nutrition suggestions, and fitness guidance to users based on their goals.
```

The program asks Gemini to create at least 15 test cases, requests JSON output, parses the response, checks all required fields, and saves valid output to `Assignment_6/generated_test_cases.json`.

**Expected output shape (the actual count and wording are generated by Gemini):**

```text
Requirement received.
Connecting to Gemini...
Generating test cases...

15 test cases generated.
JSON validation: PASS
File saved: generated_test_cases.json
```

This assignment needs internet access, a valid API key and model access. API quotas, rate limits or account restrictions may prevent a call. The code prints the exception type and message; it never prints the API key. Check Google's current [Gemini API quickstart](https://ai.google.dev/gemini-api/docs/quickstart), [models list](https://ai.google.dev/gemini-api/docs/models) and [structured output guide](https://ai.google.dev/gemini-api/docs/structured-output) if the API/model behavior changes.

## 9. Assignment 7 – Prompt Library Management System

**Files:**

- `Assignment_7/prompt_library.json` – initial seven prompt categories.
- `Assignment_7/prompt_library.py` – functions for Add, Retrieve, Update, Delete and List.

**Run:**

```powershell
python .\Assignment_7\prompt_library.py
```

A menu appears:

```text
1. Add prompt
2. Retrieve prompt by ID
3. Update prompt
4. Delete prompt
5. List all prompts
6. List prompts by category
7. Exit
```

To retrieve a prompt, enter `2`, then enter `PR002`. To list all prompts, enter `5`. Every add, update or delete operation saves the changed library to `prompt_library.json`.

## 10. Run all assignments in order

Run these commands one by one from the project root:

```powershell
python .\Assignment_1\response_validation.py
python .\Assignment_2\test_engine.py
python .\Assignment_3\json_test_execution.py
python .\Assignment_4\quality_evaluator.py
python .\Assignment_5\exception_testing.py
python .\Assignment_6\test_generator.py
python .\Assignment_7\prompt_library.py
```

Assignment 6 calls the live Gemini API and may use your API quota. Assignments 1–5 and 7 can be practised without an API key.

## 11. Important learning points

| Assignment | Main Python concepts |
|---|---|
| 1 | Lists, dictionaries, loops, if/else, strings |
| 2 | Functions, parameters, return values, loops |
| 3 | JSON loading/dumping, file handling, exceptions |
| 4 | Functions, conditions, string checks, validation |
| 5 | try/except, KeyError, TypeError, error logging |
| 6 | API integration, `.env`, JSON parsing, schema validation |
| 7 | Dictionary/list operations, CRUD, JSON persistence |

## 12. Submission checklist

- [ ] Assignment 1 script runs and displays PASS/FAIL totals.
- [ ] Assignment 2 uses both required functions and displays pass percentage.
- [ ] Assignment 3 contains at least 15 JSON test cases and creates `test_results.json`.
- [ ] Assignment 4 contains at least 10 scenarios and four individual quality checks.
- [ ] Assignment 5 contains at least 20 cases, continues after exceptions and creates `errors.json`.
- [ ] Assignment 6 uses `.env`, Gemini API, JSON parsing and structure validation.
- [ ] Assignment 7 supports add, retrieve, update, delete and list operations.
- [ ] Actual execution screenshots are captured for submission.

---

**Prepared as a beginner-friendly starter project.** Read each file and understand the functions before submitting it. Adjust sample chatbot responses and test data to match the exact requirements given by your trainer.

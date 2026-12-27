"""Assignment 7: Add, retrieve, update, delete and list reusable prompts."""

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LIBRARY_FILE = BASE_DIR / "prompt_library.json"


def load_prompts():
    """Read the prompt library. Create an empty JSON list if the file is absent."""
    if not LIBRARY_FILE.exists():
        save_prompts([])
        return []

    try:
        with LIBRARY_FILE.open("r", encoding="utf-8") as file:
            prompts = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError(f"prompt_library.json contains invalid JSON: {error}") from error

    if not isinstance(prompts, list):
        raise ValueError("prompt_library.json must contain a list.")
    return prompts


def save_prompts(prompts):
    """Save the entire prompt library to JSON."""
    with LIBRARY_FILE.open("w", encoding="utf-8") as file:
        json.dump(prompts, file, indent=4, ensure_ascii=False)


def add_prompt(prompt_id, category, purpose, prompt_text):
    prompts = load_prompts()
    if any(item["prompt_id"].lower() == prompt_id.lower() for item in prompts):
        print("A prompt with this ID already exists.")
        return

    new_prompt = {
        "prompt_id": prompt_id,
        "category": category,
        "purpose": purpose,
        "prompt": prompt_text,
        "version": "1.0",
    }
    prompts.append(new_prompt)
    save_prompts(prompts)
    print("Prompt added successfully.")


def get_prompt(prompt_id):
    prompts = load_prompts()
    for item in prompts:
        if item["prompt_id"].lower() == prompt_id.lower():
            return item
    return None


def update_prompt(prompt_id, new_prompt_text):
    prompts = load_prompts()
    for item in prompts:
        if item["prompt_id"].lower() == prompt_id.lower():
            item["prompt"] = new_prompt_text
            item["version"] = "1.1"
            save_prompts(prompts)
            print("Prompt updated successfully.")
            return
    print("Prompt ID not found.")


def delete_prompt(prompt_id):
    prompts = load_prompts()
    remaining = [item for item in prompts if item["prompt_id"].lower() != prompt_id.lower()]

    if len(remaining) == len(prompts):
        print("Prompt ID not found.")
        return

    save_prompts(remaining)
    print("Prompt deleted successfully.")


def list_prompts(category=None):
    prompts = load_prompts()
    selected = prompts

    if category:
        selected = [
            item for item in prompts
            if item["category"].lower() == category.lower()
        ]

    if not selected:
        print("No prompts found.")
        return

    print("\nPrompt Library")
    for item in selected:
        print(f"{item['prompt_id']} - {item['category']} (Version {item['version']})")


def show_prompt(prompt_id):
    item = get_prompt(prompt_id)
    if item:
        print("\nPrompt Retrieved Successfully")
        print(json.dumps(item, indent=4, ensure_ascii=False))
    else:
        print("Prompt ID not found.")


def main():
    while True:
        print("\n===== Prompt Library Management =====")
        print("1. Add prompt")
        print("2. Retrieve prompt by ID")
        print("3. Update prompt")
        print("4. Delete prompt")
        print("5. List all prompts")
        print("6. List prompts by category")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            prompt_id = input("Prompt ID (example PR008): ").strip()
            category = input("Category: ").strip()
            purpose = input("Purpose: ").strip()
            prompt_text = input("Prompt text: ").strip()
            if all([prompt_id, category, purpose, prompt_text]):
                add_prompt(prompt_id, category, purpose, prompt_text)
            else:
                print("All fields are required.")

        elif choice == "2":
            show_prompt(input("Enter Prompt ID: ").strip())

        elif choice == "3":
            prompt_id = input("Enter Prompt ID to update: ").strip()
            new_text = input("Enter the new prompt text: ").strip()
            if new_text:
                update_prompt(prompt_id, new_text)
            else:
                print("New prompt text cannot be empty.")

        elif choice == "4":
            prompt_id = input("Enter Prompt ID to delete: ").strip()
            delete_prompt(prompt_id)

        elif choice == "5":
            list_prompts()

        elif choice == "6":
            category = input("Enter category: ").strip()
            list_prompts(category)

        elif choice == "7":
            print("Exiting Prompt Library. Goodbye!")
            break

        else:
            print("Invalid choice. Enter a number from 1 to 7.")


if __name__ == "__main__":
    main()

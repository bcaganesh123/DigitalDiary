
import os
from datetime import datetime

FILE_NAME = "diary.txt"


def is_valid_date(date_str):
    """Validates if the date matches YYYY-MM-DD format."""
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def load_notes():
    """Loads notes from diary.txt as a list of (date, text) tuples."""
    notes = []
    if not os.path.exists(FILE_NAME):
        return notes

    with open(FILE_NAME, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if "|" in line:
                date_part, text_part = line.split("|", 1)
                notes.append((date_part.strip(), text_part.strip()))
    return notes


def save_notes(notes):
    """Saves the list of notes back to diary.txt."""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for date_str, text in notes:
            file.write(f"{date_str}|{text}\n")


def add_note():
    """Adds a new dated note after validating date and text."""
    date_str = input("Date (YYYY-MM-DD): ").strip()
    if not is_valid_date(date_str):
        print("Invalid date. Use YYYY-MM-DD.")
        return

    text = input("Text: ").strip()
    if not text:
        print("Note text cannot be empty.")
        return

    notes = load_notes()
    notes.append((date_str, text))
    save_notes(notes)
    print("Note saved.")


def view_notes():
    """Displays all saved notes numbered starting from 1."""
    notes = load_notes()
    if not notes:
        print("No notes found. Your diary is empty.")
        return

    for idx, (date_str, text) in enumerate(notes, start=1):
        print(f"{idx} | {date_str} | {text}")


def search_notes():
    """Searches notes by keyword (case-insensitive) using lower, strip, and find."""
    notes = load_notes()
    if not notes:
        print("No notes found. Your diary is empty.")
        return

    keyword = input("Enter keyword to search: ").strip().lower()
    if not keyword:
        print("Keyword cannot be empty.")
        return

    matched = []
    for idx, (date_str, text) in enumerate(notes, start=1):
        # Using strip(), lower(), and find() as specified in requirements
        if text.strip().lower().find(keyword) != -1 or date_str.find(keyword) != -1:
            matched.append((idx, date_str, text))

    if not matched:
        print("No matching notes found.")
    else:
        print(f"Found {len(matched)} notes")
        for idx, date_str, text in matched:
            print(f"{idx} | {date_str} | {text}")


def delete_note():
    """Deletes a note by its 1-based note number."""
    notes = load_notes()
    if not notes:
        print("No notes found. Your diary is empty.")
        return

    choice = input("Enter note number to delete: ").strip()
    if not choice.isdigit():
        print(f"Note number {choice} not found.")
        return

    note_num = int(choice)
    if note_num < 1 or note_num > len(notes):
        print(f"Note number {note_num} not found.")
        return

    notes.pop(note_num - 1)
    save_notes(notes)
    print(f"Note {note_num} deleted. Notes left: {len(notes)}")


def main():
    while True:
        print("\n--- Digital Diary / Notes Manager ---")
        print("1. Add")
        print("2. View all")
        print("3. Search")
        print("4. Delete")
        print("5. Exit")

        option = input("Choose an option (1-5): ").strip()

        if option == "1":
            add_note()
        elif option == "2":
            view_notes()
        elif option == "3":
            search_notes()
        elif option == "4":
            delete_note()
        elif option == "5":
            print("Exiting Digital Diary. Goodbye!")
            break
        else:
            print("Invalid option. Please choose between 1 and 5.")


if __name__ == "__main__":
    main()

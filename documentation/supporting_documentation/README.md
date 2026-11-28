# Digital Diary / Notes Manager — Supporting Documentation

**Problem Statement:** 55  
**Student:** Ganesh Kumar Tiwari  
**ERP No.:** RU-25-10509  
**Program:** BCA-AIML | **Semester:** 3rd | **Section:** 3A  
**Language:** Python 3

## Project overview
A menu-driven console diary application. It lets a user add a dated note, view all saved notes, search notes by keyword (case-insensitive), and delete a note by its displayed number.

## Requirements
- Python 3.9 or newer
- No third-party packages required

## Run the program
1. Keep `digital_diary_manager.py` in a folder where the program can create/read `diary.txt`.
2. Open a terminal in that folder.
3. Run `python digital_diary_manager.py`.
4. Choose an option from 1 to 5.

The program creates `diary.txt` automatically when the first note is saved. If the file does not exist, the diary is treated as empty.

## Data format
Each saved note is stored on one line in `diary.txt` using this format:

`YYYY-MM-DD|note text`

The vertical bar (`|`) separates the date and note text. The application displays note numbers starting at 1 based on the current file order. Deleting a note removes that line and the remaining notes are displayed with updated numbers.

## Features and validation
- Validates dates using the `YYYY-MM-DD` format and Python's calendar-date validation.
- Rejects invalid dates and blank note text.
- Displays all notes with their current sequence numbers.
- Searches note text without case sensitivity using `lower()` and `find()`; the date is also checked for the keyword.
- Rejects blank search keywords.
- Deletes a note using its 1-based displayed number and validates the number.
- Reads and writes UTF-8 text files.

## Menu
1. Add a note
2. View all notes
3. Search notes
4. Delete a note
5. Exit

## Notes
- Data is stored locally in a plain-text file; no database or internet connection is needed.
- Keep `diary.txt` in the program's working directory. If it is missing, the program starts with an empty diary.

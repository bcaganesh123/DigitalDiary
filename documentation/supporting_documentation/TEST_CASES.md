# Test Cases — Digital Diary / Notes Manager

| ID | Scenario | Steps / input | Expected result |
|---|---|---|---|
| TC-01 | Add a valid note | Choose 1; enter `2026-10-10`; enter `Started Python project` | `Note saved.` |
| TC-02 | View an empty diary | Start without `diary.txt`; choose 2 | `No notes found. Your diary is empty.` |
| TC-03 | Reject an invalid date | Choose 1; enter `10/10/2026` | `Invalid date. Use YYYY-MM-DD.` and returns to menu |
| TC-04 | Reject blank note text | Choose 1; enter `2026-10-10`; leave text blank | `Note text cannot be empty.` |
| TC-05 | View saved notes | Add a note, then choose 2 | Note is displayed with its number, date, and text |
| TC-06 | Case-insensitive search | Add a note containing `Python`; choose 3 and search `PYTHON` | Matching note is displayed |
| TC-07 | Search with no match | Choose 3 and enter a keyword absent from all notes | `No matching notes found.` |
| TC-08 | Reject blank search | Choose 3 and press Enter without a keyword | `Keyword cannot be empty.` |
| TC-09 | Delete an existing note | Add two notes; choose 4; enter `1` | First note is deleted and remaining count is displayed |
| TC-10 | Reject an invalid delete number | Choose 4 and enter a number outside the available range | `Note number ... not found.` |
| TC-11 | Reject non-numeric delete input | Choose 4 and enter `abc` | `Note number abc not found.` |
| TC-12 | Exit | Choose 5 | `Exiting Digital Diary. Goodbye!` |

"""Text File Analyzer - Version 1: functions + user-defined modules + one class."""
import os
import textwrap

import file_utils
import text_utils
from report import ReportWriter

MENU = """
===== TEXT FILE ANALYZER =====
1. Display file
2. Backup file
3. File statistics
4. Unique words
5. Word frequency
6. Search a word
7. Extract email IDs
8. Save report
0. Exit"""


def ask(prompt):
    print(prompt)
    return input(">> ").strip()


def open_file():
    """Keep asking until a readable, non-empty text file is given."""
    prompt = "Enter file name:"
    while True:
        name = ask(prompt)
        if name.lower() == "q":
            raise SystemExit("Goodbye.")
        try:
            return name, file_utils.read_text_file(name)
        except FileNotFoundError:
            print(f"Error: file '{name}' was not found.")
        except IsADirectoryError:
            print(f"Error: '{name}' is a folder, not a file.")
        except PermissionError:
            print(f"Error: no permission to read '{name}'.")
        except UnicodeDecodeError:
            print("Error: this is not a plain UTF-8 text file.")
        except file_utils.EmptyFileError:
            print(f"Error: '{name}' is empty. Please choose another file.")
        except (ValueError, OSError) as err:
            print(f"Error: {err}")
        prompt = "Enter file name (or q to quit):"


def display_file(path, content):
    print(f"\n--- {path} ---")
    print(content.rstrip("\n"))
    print("--- end of file ---")


def backup(path, content):
    dest = ask("Enter backup file name:")
    try:
        try:
            file_utils.backup_file(path, dest)
        except FileExistsError:
            if ask(f"'{dest}' already exists. Overwrite it? (y/n):").lower() != "y":
                print("Backup cancelled.")
                return
            file_utils.backup_file(path, dest, overwrite=True)
        print(f"Backup saved as '{dest}'.")
    except (ValueError, OSError) as err:
        print(f"Backup failed: {err}")


def statistics(path, content):
    print(f"Lines      : {text_utils.count_lines(content)}")
    print(f"Words      : {len(text_utils.get_words(content))}")
    print(f"Characters : {text_utils.count_characters(content)}")


def show_unique(path, content):
    unique = text_utils.unique_words(text_utils.get_words(content))
    print(textwrap.fill(", ".join(unique), width=78))
    print(f"({len(unique)} unique words)")


def show_frequency(path, content):
    freq = text_utils.word_frequency(text_utils.get_words(content))
    print(f"{'Word':<20}Count")
    for word, count in sorted(freq.items()):
        print(f"{word:<20}{count}")
    print("\nTop 5 most frequent words:")
    for rank, (word, count) in enumerate(text_utils.top_words(freq), 1):
        print(f"{rank}. {word} - {count}")


def search(path, content):
    word = ask("Enter word:")
    cleaned = text_utils.clean_word(word)
    if not cleaned:
        print("Please enter a valid word.")
        return
    freq = text_utils.word_frequency(text_utils.get_words(content))
    n = text_utils.occurrences(freq, cleaned)
    print(f"'{cleaned}' occurs {n} {'time' if n == 1 else 'times'}.")


def show_emails(path, content):
    emails = text_utils.find_emails(content)
    print("\n".join(emails) if emails else "No email IDs found.")


def save_report(path, content):
    try:
        print(f"Report saved as '{ReportWriter(path, content).save()}'.")
    except OSError as err:
        print(f"Could not save the report: {err}")


def main():
    path, content = open_file()
    actions = {"1": display_file, "2": backup, "3": statistics, "4": show_unique,
               "5": show_frequency, "6": search, "7": show_emails, "8": save_report}
    while True:
        print(MENU)
        try:
            choice = ask("Enter your choice:")
        except (EOFError, KeyboardInterrupt):
            choice = "0"
        if choice == "0":
            print("Thank you for using Text File Analyzer.")
            break
        if choice in actions:
            actions[choice](path, content)
        else:
            print("Invalid choice. Please enter a number from 0 to 8.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye.")

"""Reading a text file safely and making backups (user-defined module)."""
import os
import shutil


class EmptyFileError(Exception):
    """Raised when the file has no text in it."""


def read_text_file(path):
    """Return the file's text. Raises FileNotFoundError, EmptyFileError, ... (handled by the menu)."""
    if not path.strip():
        raise ValueError("No file name was entered.")
    with open(path, "r", encoding="utf-8-sig") as handle:   # 'r' = read only, the original is never changed
        content = handle.read()
    if not content.strip():
        raise EmptyFileError("The file is empty.")
    return content


def same_file(path_a, path_b):
    """True if both names point to the same file on disk."""
    a = os.path.normcase(os.path.realpath(path_a))
    b = os.path.normcase(os.path.realpath(path_b))
    return a == b


def backup_file(source, destination, overwrite=False):
    """Copy source to destination. The original file is never touched."""
    if not destination.strip():
        raise ValueError("Backup file name cannot be empty.")
    if same_file(source, destination):
        raise ValueError("The backup name must be different from the original file name.")
    if os.path.exists(destination) and not overwrite:
        raise FileExistsError(destination)
    shutil.copy2(source, destination)
    return destination

"""Shared helpers for formatting text and building export paths.

Attributes:
-----------
DEFAULT_EXPORT_DIR: pathlib.Path
    Directory used for exported files when no target directory is provided by the user.
    ~/Documents/ApalePy_exports
"""

from pathlib import Path
DEFAULT_EXPORT_DIR = Path.home() / "Documents" / "ApalePy_exports"

def title_case(my_string):
    """Convert a string to title case, keeping a set list of words lowercase.

    Parameters:
    -----------
    my_string: str
        The string to convert to title case.

    Returns:
    --------
    str
        The title-case version of my_string.
    
    Raises:
    -------
    AssertionError
        If my_string is not a string.
    """

    assert isinstance(my_string, str), "my_string must be a string."

    new_string = []

    lowercase_words = {"a",
                        "an",
                        "the",
                        "and",
                        "as",
                        "but",
                        "for",
                        "if",
                        "nor",
                        "or",
                        "so",
                        "yet",
                        "at",
                        "by",
                        "in",
                        "of",
                        "on",
                        "per",
                        "to",
                        "up",
                        "via"}

    separate_words = my_string.lower().split()

    for i, word in enumerate(separate_words):
        if i == 0 or word not in lowercase_words:
            new_string.append(word.capitalize())
        else:
            new_string.append(word)

    return " ".join(new_string)

def make_dir(
    
        filename: str = "output",
        target_dir: str | Path | None = None,
        extension: str = ".docx",
    ) -> Path:

    """Create the export directory if no directory is supplied by the user, and returns the file path.
    
    Parameters:
    -----------
    filename: str (optional)
        Name of the file. Default is "output".
    target_dir: str or pathlib.Path or None (optional)
        Directory to place the file in. If None, DEFAULT_EXPORT_DIR is used. Default is None.
    extension: str (optional)
        File extension, with or without the leading dot. Default is ".docx".

    Returns:
    --------
    pathlib.Path
        Full path to the file, inside the target directory.
    
    Raises:
    -------
    AssertionError
        If filename is not a string, is empty, has whitespace or contains a path separator.
        If target_dir is not a string, pathlib.Path, None, or an empty string.
        If extension is not a string, is empty, or is just a period.
    """
    
    assert isinstance(filename, str), f"filename must be a str, got {type(filename).__name__}"
    assert filename.strip(), "filename cannot be empty or whitespace"
    assert "/" not in filename and "\\" not in filename, (
        "filename should be a file name only, not a path (use target_dir for folders)"
    )

    # Validate target_dir
    assert target_dir is None or isinstance(target_dir, (str, Path)), (
        f"target_dir must be a str, Path, or None, got {type(target_dir).__name__}"
    )
    if isinstance(target_dir, str):
        assert target_dir.strip(), "target_dir cannot be an empty string"

    # Validate extension
    assert isinstance(extension, str), f"extension must be a str, got {type(extension).__name__}"
    assert extension.strip() and extension.strip() != ".", (
        "extension cannot be empty, whitespace, or just '.'"
    )
    """Creates the target directory if needed and returns the full file path."""
    save_dir = Path(target_dir) if target_dir is not None else DEFAULT_EXPORT_DIR
    save_dir.mkdir(parents=True, exist_ok=True)

    ext = extension if extension.startswith(".") else f".{extension}"
    file_path = save_dir / filename
    if file_path.suffix.lower() != ext.lower():
        file_path = Path(f"{file_path}{ext}")

    return file_path

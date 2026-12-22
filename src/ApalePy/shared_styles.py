from pathlib import Path
DEFAULT_EXPORT_DIR = Path.home() / "Documents" / "ApalePy_exports"

def title_case(my_string):
    """Convert a string to title case, keeping minor words lowercase.

    Parameters:
    -----------
    my_string: str
        The text to convert.

    Returns:
    --------
    str
        The title-cased text. The first word is always capitalized, and
        minor words such as "a", "of" and "the" are lowercase.
    """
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
        """Creates the target directory if needed and returns the full file path.
        Parameters: 
        filename: string name of exportable file, default = "output"
        target_dir: path or string stype with file directory, default none (default is included in class, this is a helper function)
        extension: string type of filetype, default = .docx (could allow function to be expanded to create directories for other file types)
        Returns:
        Full path with directory and filename
        Raises:
        TypeError if filename is not string type
        ValueError if filename is empty or contains slashes
        TypeError if directory is not a string, path type, or if there is no directory (that wouldn't happen unless explicitly defined as None, since there is a default
        directory in the tables class)
        ValueError if directory is an empty string
        TypeError if extentsion is not a string type
        ValueError if extension is just a point
        """
        # Validate filename
        if not isinstance(filename, str):
            raise TypeError(f"filename must be a str, got {type(filename).__name__}")
        if not filename.strip():
            raise ValueError("filename cannot be empty or whitespace")
        if "/" in filename or "\\" in filename:
            raise ValueError(
                "filename should be a file name only, not a path (use target_dir for folders)"
            )

        # Validate target_dir
        if target_dir is not None and not isinstance(target_dir, (str, Path)):
            raise TypeError(
                f"target_dir must be a str, Path, or None, got {type(target_dir).__name__}"
            )
        if isinstance(target_dir, str) and not target_dir.strip():
            raise ValueError("target_dir cannot be an empty string")

        # Validate extension
        if not isinstance(extension, str):
            raise TypeError(f"extension must be a str, got {type(extension).__name__}")
        if not extension.strip() or extension.strip() == ".":
            raise ValueError("extension cannot be empty, whitespace, or just '.'")
        save_dir = Path(target_dir) if target_dir is not None else DEFAULT_EXPORT_DIR
        save_dir.mkdir(parents=True, exist_ok=True)

        ext = extension if extension.startswith(".") else f".{extension}"
        file_path = save_dir / filename
        if file_path.suffix.lower() != ext.lower():
            file_path = Path(f"{file_path}{ext}")

        return file_path





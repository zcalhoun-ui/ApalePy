from pathlib import Path
DEFAULT_EXPORT_DIR = Path.home() / "Documents" / "ApalePy_exports"

def title_case(my_string):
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



# testing
print(title_case("why sleep is essential for memory"))
print(type(title_case("why sleep is essential for memory")))


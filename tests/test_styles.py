from pathlib import Path
import pytest
from ApalePy.shared_styles import make_dir, title_case  


def test_make_dir_creates_directory_and_returns_path(tmp_path):
    d = tmp_path / "sub"
    result = make_dir(filename="report", target_dir=d, extension=".docx")

    assert d.exists()
    assert d.is_dir()
    assert result == d / "report.docx"
    assert len(list(tmp_path.iterdir())) == 1


def test_make_dir_adds_extension_if_missing_dot_or_suffix(tmp_path):
    d = tmp_path / "exports"
    result = make_dir(filename="summary", target_dir=str(d), extension="csv")

    assert result == d / "summary.csv"
    assert d.exists()


def test_make_dir_does_not_duplicate_extension(tmp_path):
    d = tmp_path / "exports"
    result = make_dir(filename="summary.docx", target_dir=d, extension=".docx")

    assert result == d / "summary.docx"


def test_make_dir_invalid_filename_raises(tmp_path):
    with pytest.raises(TypeError):
        make_dir(filename=123, target_dir=tmp_path)
    with pytest.raises(ValueError):
        make_dir(filename="   ", target_dir=tmp_path)
    with pytest.raises(ValueError):
        make_dir(filename="sub/file", target_dir=tmp_path)


def test_make_dir_invalid_target_dir_raises():
    with pytest.raises(TypeError):
        make_dir(filename="report", target_dir=123)
    with pytest.raises(ValueError):
        make_dir(filename="report", target_dir="   ")


def test_make_dir_invalid_extension_raises(tmp_path):
    with pytest.raises(TypeError):
        make_dir(filename="report", target_dir=tmp_path, extension=123)
    with pytest.raises(ValueError):
        make_dir(filename="report", target_dir=tmp_path, extension=".")
    with pytest.raises(ValueError):
        make_dir(filename="report", target_dir=tmp_path, extension="   ")

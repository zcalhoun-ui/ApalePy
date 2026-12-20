from ApalePy.stats import Stats
from ApalePy.tables import Tables
import pandas as pd
import re
import warnings
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pandas.api.types import is_bool_dtype, is_numeric_dtype
from ApalePy.shared_styles import title_case, make_dir
import pytest

# This file does not test the raise error assertions since those are tested in test_stats.py
@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "age": [10.0, 10.0, 10.0, 10.0],
        "test score": [5.0, 5.0, 10.0, 10.0],
        "sex": ["Female", "Male", "Female", "Male"],
        "fav color": ["Blue", "Orange", "Yellow", "Orange"],
    })

@pytest.fixture
def sample_summary_df():
    return pd.DataFrame({
        "Variable": ["Age", "Test Score"],
        "M (SD)": ["10.00 (0.00)", "7.50 (2.89)"],
        "Mdn [Min, Max]": ["10.00 [10.00, 10.00]", "7.50 [5.00, 10.00]"],
    })
#tests for generating summary tables

def test_apa_summary_single_column_default_decimals(sample_df):
    result = Tables(sample_df).apa_summary("age")

    assert list(result.columns) == ["Variable", "M (SD)", "Mdn [Min, Max]"]
    assert len(result) == 1
    assert result.loc[0, "Variable"] == "Age"
    assert result.loc[0, "M (SD)"] == "10.00 (0.00)"
    assert result.loc[0, "Mdn [Min, Max]"] == "10.00 [10.00, 10.00]"

def test_apa_summary_multiple_columns_and_custom_decimal(sample_df):
    result = Tables(sample_df).apa_summary("age", "test score", decimals=1)

    assert len(result) == 2
    assert list(result["Variable"]) == ["Age", "Test Score"]
    assert result.loc[1, "M (SD)"] == "7.5 (2.9)"
    assert result.loc[1, "Mdn [Min, Max]"] == "7.5 [5.0, 10.0]"

def test_apa_participants_single_column_structure(sample_df):
    result = Tables(sample_df).apa_participants("sex")

    assert list(result.columns) == ["Characteristic", "n", "%"]
    assert len(result) == 3  # 1 header row + 2 categories

    assert list(result.iloc[0]) == ["Sex", "", ""]
    assert list(result.iloc[1]) == ["   Female", 2, "50.0%"]
    assert list(result.iloc[2]) == ["   Male", 2, "50.0%"]

def test_apa_participants_multiple_column_structure(sample_df):
    result = Tables(sample_df).apa_participants("sex", "fav color")

    assert list(result.columns) == ["Characteristic", "n", "%"]
    assert len(result) == 7  # 2 header rows + 5 category levels total

    assert list(result.iloc[3]) == ["Fav Color", "", ""]
    assert list(result.iloc[5]) == ["   Blue", 1, "25.0%"]
    assert list(result.iloc[4]) == ["   Orange", 2, "50.0%"]
    assert list(result.iloc[6]) == ["   Yellow", 1, "25.0%"]

# tests for to_docx
# tests for make_dir() can be found in test_styles.py

def test_to_docx_creates_file_and_writes_content(tmp_path, sample_df, sample_summary_df):
    tables = Tables(sample_df)
    file_path = tables.to_docx(
        summary_df=sample_summary_df,
        filename="apa_test.docx",
        output_dir=tmp_path,
        title="summary of participant ages",
        note="Ages are reported in years.",
    )

    assert file_path == tmp_path / "apa_test.docx"
    assert file_path.exists()

    doc = Document(file_path)
    paragraphs = [p.text for p in doc.paragraphs]

    assert "Table 1" in paragraphs
    assert "Summary of Participant Ages" in paragraphs  # confirms title_case ran
    assert "Note. Ages are reported in years." in paragraphs
    assert len(doc.tables) == 1

    table = doc.tables[0]
    assert len(table.rows) == 3  # 1 header + 2 data rows
    assert [c.text for c in table.rows[0].cells] == ["Variable", "M (SD)", "Mdn [Min, Max]"]
    assert [c.text for c in table.rows[1].cells] == ["Age", "10.00 (0.00)", "10.00 [10.00, 10.00]"]





def test_to_docx_warns_and_defaults_title_when_missing(tmp_path, sample_df, sample_summary_df):
    tables = Tables(sample_df)

    with pytest.warns(UserWarning, match="No title has been provided"):
        file_path = tables.to_docx(
            summary_df=sample_summary_df,
            filename="no_title.docx",
            output_dir=tmp_path,
            title=None,
        )

    doc = Document(file_path)
    paragraphs = [p.text for p in doc.paragraphs]
    assert "Descriptive Statistics" in paragraphs

def test_to_docx_append_true_vs_false(tmp_path, sample_df, sample_summary_df):
    tables = Tables(sample_df)

    # First table
    file_path = tables.to_docx(
        summary_df=sample_summary_df,
        filename="multi.docx",
        output_dir=tmp_path,
        title="First Table",
    )
    # Append second table
    tables.to_docx(
        summary_df=sample_summary_df,
        filename="multi.docx",
        output_dir=tmp_path,
        title="Second Table",
        append=True,
    )
    doc = Document(file_path)
    assert len(doc.tables) == 2

    # Overwrite with append=False
    tables.to_docx(
        summary_df=sample_summary_df,
        filename="multi.docx",
        output_dir=tmp_path,
        title="Fresh Table",
        append=False,
    )
    doc = Document(file_path)
    assert len(doc.tables) == 1

def test_to_docx_invalid_inputs_raise(tmp_path, sample_df, sample_summary_df):
    tables = Tables(sample_df)

    with pytest.raises(TypeError):
        tables.to_docx(summary_df="not a df", output_dir=tmp_path, title="Test")

    with pytest.raises(ValueError):
        tables.to_docx(summary_df=pd.DataFrame(), output_dir=tmp_path, title="Test")

    with pytest.raises(TypeError):
        tables.to_docx(summary_df=sample_summary_df, output_dir=tmp_path, title="Test", note=123)

    with pytest.raises(TypeError):
        tables.to_docx(summary_df=sample_summary_df, output_dir=tmp_path, title="Test", append="yes")



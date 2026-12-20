from ApalePy.stats import Stats
import pandas as pd
from pandas.api.types import is_bool_dtype, is_numeric_dtype
import pytest

@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "age": [10.0, 10.0, 10.0, 10.0],
        "score": [5.0, 5.0, 10.0, 10.0],
        "sex": ["Female", "Male", "Female", "Male"],
        "fav_color": ["Blue", "Orange", "Yellow", "Orange"],
    })

@pytest.fixture
# Validation tests
def df_with_na():
    return pd.DataFrame({
        "group_code": [1, 2, None, 5],
        "sex": ["Female", "Male", None, "Female"],
    })

def test_validate_columns_cat_returns_category_dtype(sample_df):
    stats = Stats(sample_df)
    result = stats.validate_columns_cat(["sex", "fav_color"])

    assert list(result.columns) == ["sex", "fav_color"]
    assert len(result) == len(sample_df)
    assert all(result[col].dtype.name == "category" for col in result.columns)


def test_validate_columns_cat_allows_numeric_columns(sample_df):
    stats = Stats(sample_df)
    result = stats.validate_columns_cat(["score"])

    assert result["score"].dtype.name == "category"
    

def test_validate_columns_cat_empty_columns_raises(sample_df):
    stats = Stats(sample_df)
    with pytest.raises(ValueError, match="Provide at least one column"):
        stats.validate_columns_cat([])


def test_validate_columns_cat_raises_on_na_when_drop_na_false(df_with_na):
    stats = Stats(df_with_na, dropNA=False)
    with pytest.raises(ValueError, match="NaN"):
        stats.validate_columns_cat(["sex", "group_code"])


def test_validate_columns_cat_drops_na_when_drop_na_true(df_with_na):
    stats = Stats(df_with_na, dropNA=True)
    result = stats.validate_columns_cat(["sex", "group_code"])

    assert len(result) == 3
    assert not result.isna().any().any()
    assert all(result[col].dtype.name == "category" for col in result.columns)

def test_validate_columns_num_raises_on_na_when_drop_na_false(df_with_na):
    stats = Stats(df_with_na, dropNA=False)
    with pytest.raises(ValueError, match="NaN"):
        stats.validate_columns_num(["group_code"])


def test_validate_columns_num_drops_na_when_drop_na_true(df_with_na):
    stats = Stats(df_with_na, dropNA=True)
    result = stats.validate_columns_num(["group_code"])

    assert len(result) == 3
    assert not result.isna().any().any()
    assert all(pd.api.types.is_numeric_dtype(result[col]) for col in result.columns)

def test_validate_columns_num_empty_columns_raises(sample_df):
    stats = Stats(sample_df)
    with pytest.raises(ValueError, match="Provide at least one column"):
        stats.validate_columns_num([])

# Statistic tests
def test_mean(sample_df):
    mean = {'age': 10.0}
    stats = Stats(sample_df)
    result = stats.mean("age")
    assert result == mean

def test_median(sample_df):
    median = {'age': 10.0}
    stats = Stats(sample_df)
    result = stats.median("age")
    assert result == median

def test_stdev(sample_df):
    stdev = {'age': 0.0}
    stats = Stats(sample_df)
    result = stats.stdev("age")
    assert result == stdev

def test_minmax(sample_df):
    minmax = {'age': (10.0, 10.0)}
    stats = Stats(sample_df)
    result = stats.minmax("age")
    assert result == minmax

def test_range(sample_df):
    range = {'age': 0.0}
    stats = Stats(sample_df)
    result = stats.data_range("age")
    assert result == range

def test_vars(sample_df):
    vars = {'age': 0.0}
    stats = Stats(sample_df)
    result = stats.vars("age")
    assert result == vars

def test_cat_prorp_single_column(sample_df):
    result = Stats(sample_df).cat_prorp("sex")

    assert result == {
        "sex": {
            "Count": {"Female": 2, "Male": 2},
            "Percentage": {"Female": 50.0, "Male": 50.0},
        }
    }


def test_cat_prorp_multiple_columns(sample_df):
    result = Stats(sample_df).cat_prorp("sex", "fav_color")

    assert result == {
        "sex": {
            "Count": {"Female": 2, "Male": 2},
            "Percentage": {"Female": 50.0, "Male": 50.0},
        },
        "fav_color": {
            "Count": {"Blue": 1, "Orange": 2, "Yellow": 1},
            "Percentage": {"Blue": 25.0, "Orange": 50.0, "Yellow": 25.0},
        },
    }

def test_cat_prorp_rounding():
    df = pd.DataFrame({"group": ["A", "B", "C"]})
    result = Stats(df).cat_prorp("group")

    assert result["group"]["Percentage"] == {"A": 33.3, "B": 33.3, "C": 33.3}


    
"""Tests for data cleaning functionality."""

import pytest
import pandas as pd
import numpy as np
from utils.data_cleaner import DataCleaner


@pytest.fixture
def sample_dataframe():
    """Create a sample dataframe for testing."""
    return pd.DataFrame({
        "id": [1, 2, 3, 1, 5],
        "name": ["Alice ", " Bob", "Charlie", "Alice ", "Eve"],
        "age": [25, 30, 35, np.nan, 45],
        "salary": [50000.0, 60000.0, "55000.0", 65000.0, 70000.0],
    })


def test_remove_duplicates(sample_dataframe):
    """Test duplicate removal."""
    df = sample_dataframe.copy()
    cleaned = DataCleaner.remove_duplicates(df)
    assert len(cleaned) == len(df) - 1


def test_handle_missing_values_drop_rows(sample_dataframe):
    """Test missing value handling with drop_rows."""
    df = sample_dataframe.copy()
    cleaned = DataCleaner.handle_missing_values(df, strategy="drop_rows")
    assert cleaned["age"].isnull().sum() == 0


def test_handle_missing_values_fill_value(sample_dataframe):
    """Test missing value handling with fill_value."""
    df = sample_dataframe.copy()
    cleaned = DataCleaner.handle_missing_values(df, strategy="fill_value", fill_value=0)
    assert cleaned["age"].isnull().sum() == 0


def test_clean_whitespace(sample_dataframe):
    """Test whitespace cleaning."""
    df = sample_dataframe.copy()
    cleaned = DataCleaner.clean_whitespace(df)
    assert cleaned["name"].iloc[0] == "Alice"
    assert cleaned["name"].iloc[1] == "Bob"


def test_convert_data_types(sample_dataframe):
    """Test data type conversion."""
    df = sample_dataframe.copy()
    cleaned = DataCleaner.convert_data_types(df)
    # Check that salary was converted to numeric where possible
    assert cleaned["salary"].dtype in [np.float64, float]


def test_detect_datetime_columns():
    """Test datetime column detection."""
    df = pd.DataFrame({
        "date_col": ["2024-01-01", "2024-01-02", "2024-01-03"],
        "name": ["Alice", "Bob", "Charlie"],
    })
    datetime_cols = DataCleaner.detect_datetime_columns(df)
    assert "date_col" in datetime_cols


def test_comprehensive_clean(sample_dataframe):
    """Test comprehensive cleaning pipeline."""
    df = sample_dataframe.copy()
    cleaned = DataCleaner.comprehensive_clean(df)
    assert isinstance(cleaned, pd.DataFrame)
    assert len(cleaned) <= len(df)

"""Tests for data profiling functionality."""

import pytest
import pandas as pd
import numpy as np
from services.profiling import DataProfiler


@pytest.fixture
def sample_dataframe():
    """Create a sample dataframe for testing."""
    return pd.DataFrame({
        "id": [1, 2, 3, 4, 5, None],
        "name": ["Alice", "Bob", "Charlie", "David", "Eve", "Frank"],
        "age": [25, 30, 35, None, 45, 50],
        "salary": [50000.0, 60000.0, 55000.0, 65000.0, 70000.0, 75000.0],
        "date": pd.to_datetime(["2024-01-01", "2024-01-02", "2024-01-03",
                                "2024-01-04", "2024-01-05", "2024-01-06"]),
    })


def test_profile_dataframe_shape(sample_dataframe):
    """Test profile dataframe returns correct shape."""
    profile = DataProfiler.profile_dataframe(sample_dataframe)
    assert profile["rows"] == 6
    assert profile["columns"] == 5


def test_profile_dataframe_missing_values(sample_dataframe):
    """Test missing value detection."""
    profile = DataProfiler.profile_dataframe(sample_dataframe)
    assert profile["missing_values"]["id"] == 1
    assert profile["missing_values"]["age"] == 1
    assert profile["missing_values"]["name"] == 0


def test_profile_dataframe_duplicates(sample_dataframe):
    """Test duplicate detection."""
    df_with_dups = pd.concat([sample_dataframe, sample_dataframe.iloc[[0]]], ignore_index=True)
    profile = DataProfiler.profile_dataframe(df_with_dups)
    assert profile["duplicate_rows"] == 1


def test_profile_dataframe_column_types(sample_dataframe):
    """Test column type detection."""
    profile = DataProfiler.profile_dataframe(sample_dataframe)
    assert "name" in profile["categorical_columns"]
    assert "salary" in profile["numerical_columns"]
    assert "date" in profile["datetime_columns"]


def test_profile_empty_dataframe():
    """Test profile with empty dataframe."""
    empty_df = pd.DataFrame()
    profile = DataProfiler.profile_dataframe(empty_df)
    assert "error" in profile
    assert profile["rows"] == 0


def test_identify_data_quality_issues(sample_dataframe):
    """Test data quality issue detection."""
    issues = DataProfiler.identify_data_quality_issues(sample_dataframe)
    assert isinstance(issues, dict)
    assert "excessive_missing" in issues
    assert "constant_columns" in issues
    assert "high_cardinality" in issues


def test_get_schema_info(sample_dataframe):
    """Test schema information generation."""
    schema = DataProfiler.get_schema_info(sample_dataframe, max_rows=3)
    assert "Total Rows: 6" in schema
    assert "Total Columns: 5" in schema
    assert "name: object" in schema
    assert "age: float64" in schema

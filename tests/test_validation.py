"""Tests for security and validation."""

import pytest
from utils.security import SafeCodeExecutor, SecurityError
from utils.validators import DataValidator
import pandas as pd


class TestSafeCodeExecutor:
    """Tests for code execution security."""

    def test_safe_code_execution(self):
        """Test safe code execution."""
        executor = SafeCodeExecutor()
        code = """
result = 5 + 3
"""
        result = executor.execute(code)
        assert result == 8

    def test_block_os_import(self):
        """Test that os import is blocked."""
        executor = SafeCodeExecutor()
        code = "import os"
        with pytest.raises(SecurityError):
            executor.execute(code)

    def test_block_sys_import(self):
        """Test that sys import is blocked."""
        executor = SafeCodeExecutor()
        code = "import sys"
        with pytest.raises(SecurityError):
            executor.execute(code)

    def test_block_subprocess_import(self):
        """Test that subprocess import is blocked."""
        executor = SafeCodeExecutor()
        code = "import subprocess"
        with pytest.raises(SecurityError):
            executor.execute(code)

    def test_block_exec_builtin(self):
        """Test that exec is blocked."""
        executor = SafeCodeExecutor()
        code = "result = exec('print(1)')"
        with pytest.raises(SecurityError):
            executor.execute(code)

    def test_block_eval_builtin(self):
        """Test that eval is blocked."""
        executor = SafeCodeExecutor()
        code = "result = eval('5+3')"
        with pytest.raises(SecurityError):
            executor.execute(code)

    def test_block_open_builtin(self):
        """Test that open is blocked."""
        executor = SafeCodeExecutor()
        code = "result = open('/etc/passwd')"
        with pytest.raises(SecurityError):
            executor.execute(code)

    def test_pandas_dataframe_execution(self):
        """Test execution with pandas dataframe."""
        executor = SafeCodeExecutor()
        df = pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6]})
        code = """
result = df['a'].sum()
"""
        result = executor.execute(code, {"df": df})
        assert result == 6

    def test_pandas_groupby_execution(self):
        """Test execution with pandas groupby."""
        executor = SafeCodeExecutor()
        df = pd.DataFrame({
            "category": ["A", "B", "A", "B"],
            "value": [10, 20, 30, 40]
        })
        code = """
result = df.groupby('category')['value'].sum()
"""
        result = executor.execute(code, {"df": df})
        assert result["A"] == 40
        assert result["B"] == 60

    def test_invalid_syntax(self):
        """Test that invalid syntax raises error."""
        executor = SafeCodeExecutor()
        code = "this is not valid python"
        with pytest.raises(SecurityError):
            executor.execute(code)


class TestDataValidator:
    """Tests for data validation."""

    def test_validate_csv_file_valid(self):
        """Test valid CSV validation."""
        csv_content = b"name,age\nAlice,25\nBob,30"
        is_valid, error = DataValidator.validate_csv_file(csv_content)
        assert is_valid
        assert error == ""

    def test_validate_csv_file_empty(self):
        """Test empty CSV validation."""
        csv_content = b""
        is_valid, error = DataValidator.validate_csv_file(csv_content)
        assert not is_valid
        assert "empty" in error.lower()

    def test_validate_file_size_valid(self):
        """Test valid file size."""
        is_valid, error = DataValidator.validate_file_size(1000)
        assert is_valid

    def test_validate_file_size_too_large(self):
        """Test oversized file."""
        is_valid, error = DataValidator.validate_file_size(
            60 * 1024 * 1024  # 60MB, default max is 50MB
        )
        assert not is_valid

    def test_validate_dataframe_valid(self):
        """Test valid dataframe."""
        df = pd.DataFrame({"a": [1, 2], "b": [3, 4]})
        is_valid, error = DataValidator.validate_dataframe(df)
        assert is_valid

    def test_validate_dataframe_empty(self):
        """Test empty dataframe."""
        df = pd.DataFrame()
        is_valid, error = DataValidator.validate_dataframe(df)
        assert not is_valid

    def test_validate_question_valid(self):
        """Test valid question."""
        is_valid, error = DataValidator.validate_question("What is the average?")
        assert is_valid

    def test_validate_question_empty(self):
        """Test empty question."""
        is_valid, error = DataValidator.validate_question("")
        assert not is_valid

    def test_validate_question_too_long(self):
        """Test very long question."""
        long_question = "a" * 1001
        is_valid, error = DataValidator.validate_question(long_question)
        assert not is_valid

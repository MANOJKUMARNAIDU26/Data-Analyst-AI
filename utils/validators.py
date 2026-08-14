"""Data validation utilities."""

import logging
from typing import Tuple
import pandas as pd
from config.settings import settings

logger = logging.getLogger(__name__)


class DataValidator:
    """Validate data files and content."""

    @staticmethod
    def validate_csv_file(file_content: bytes) -> Tuple[bool, str]:
        """
        Validate if content is a valid CSV file.

        Args:
            file_content: Raw file content.

        Returns:
            Tuple of (is_valid, error_message).
        """
        try:
            if len(file_content) == 0:
                return False, "File is empty"

            # Try to read as CSV
            df = pd.read_csv(pd.io.common.BytesIO(file_content))

            if df.empty:
                return False, "CSV file is empty (no rows)"

            if len(df.columns) == 0:
                return False, "CSV file has no columns"

            return True, ""

        except pd.errors.EmptyDataError:
            return False, "CSV file is empty"
        except pd.errors.ParserError as e:
            return False, f"Invalid CSV format: {str(e)}"
        except UnicodeDecodeError:
            return False, "File encoding error. Please use UTF-8 encoding"
        except Exception as e:
            return False, f"Error reading file: {str(e)}"

    @staticmethod
    def validate_file_size(file_size_bytes: int) -> Tuple[bool, str]:
        """
        Validate file size against maximum.

        Args:
            file_size_bytes: File size in bytes.

        Returns:
            Tuple of (is_valid, error_message).
        """
        max_size_bytes = settings.max_upload_size_mb * 1024 * 1024

        if file_size_bytes > max_size_bytes:
            return (
                False,
                f"File too large. Maximum size: {settings.max_upload_size_mb}MB",
            )

        return True, ""

    @staticmethod
    def validate_dataframe(df: pd.DataFrame) -> Tuple[bool, str]:
        """
        Validate loaded dataframe.

        Args:
            df: Dataframe to validate.

        Returns:
            Tuple of (is_valid, error_message).
        """
        if df is None:
            return False, "Dataframe is None"

        if df.empty:
            return False, "Dataframe is empty"

        if len(df.columns) == 0:
            return False, "Dataframe has no columns"

        return True, ""

    @staticmethod
    def validate_question(question: str) -> Tuple[bool, str]:
        """
        Validate user question.

        Args:
            question: User's question.

        Returns:
            Tuple of (is_valid, error_message).
        """
        if not question or len(question.strip()) == 0:
            return False, "Question cannot be empty"

        if len(question) > 1000:
            return False, "Question is too long (max 1000 characters)"

        return True, ""

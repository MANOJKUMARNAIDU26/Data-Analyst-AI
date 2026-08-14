"""Data cleaning utilities."""

import logging
from typing import Tuple, Optional
import pandas as pd
import numpy as np

logger = logging.getLogger(__name__)


class DataCleaner:
    """Utilities for data cleaning and preprocessing."""

    @staticmethod
    def remove_duplicates(df: pd.DataFrame, keep: str = "first") -> pd.DataFrame:
        """
        Remove duplicate rows.

        Args:
            df: Input dataframe.
            keep: Which duplicates to keep ('first', 'last', False).

        Returns:
            Dataframe with duplicates removed.
        """
        initial_rows = len(df)
        cleaned = df.drop_duplicates(keep=keep)
        removed = initial_rows - len(cleaned)
        logger.info(f"Removed {removed} duplicate rows")
        return cleaned

    @staticmethod
    def handle_missing_values(
        df: pd.DataFrame,
        strategy: str = "drop_rows",
        fill_value: Optional[str] = None
    ) -> pd.DataFrame:
        """
        Handle missing values.

        Args:
            df: Input dataframe.
            strategy: 'drop_rows', 'drop_columns', 'forward_fill', 'backward_fill', 'fill_value'
            fill_value: Value to fill with if strategy is 'fill_value'.

        Returns:
            Dataframe with missing values handled.
        """
        missing_before = df.isnull().sum().sum()

        if strategy == "drop_rows":
            result = df.dropna()
        elif strategy == "drop_columns":
            result = df.dropna(axis=1)
        elif strategy == "forward_fill":
            result = df.fillna(method="ffill")
        elif strategy == "backward_fill":
            result = df.fillna(method="bfill")
        elif strategy == "fill_value" and fill_value is not None:
            result = df.fillna(fill_value)
        else:
            return df

        missing_after = result.isnull().sum().sum()
        logger.info(f"Missing values: {missing_before} -> {missing_after}")
        return result

    @staticmethod
    def convert_data_types(df: pd.DataFrame) -> pd.DataFrame:
        """
        Auto-convert data types where sensible.

        Args:
            df: Input dataframe.

        Returns:
            Dataframe with improved data types.
        """
        result = df.copy()

        for col in result.columns:
            # Try to convert to numeric
            if result[col].dtype == "object":
                try:
                    numeric = pd.to_numeric(result[col], errors="coerce")
                    if numeric.notna().sum() > len(result) * 0.8:
                        result[col] = numeric
                        logger.debug(f"Converted {col} to numeric")
                        continue
                except Exception:
                    pass

                # Try to convert to datetime
                try:
                    datetime = pd.to_datetime(result[col], errors="coerce")
                    if datetime.notna().sum() > len(result) * 0.8:
                        result[col] = datetime
                        logger.debug(f"Converted {col} to datetime")
                        continue
                except Exception:
                    pass

                # Clean whitespace in strings
                if result[col].dtype == "object":
                    result[col] = result[col].str.strip() if hasattr(result[col].str, 'strip') else result[col]

        return result

    @staticmethod
    def detect_datetime_columns(df: pd.DataFrame) -> list:
        """
        Detect columns that should be datetime.

        Args:
            df: Input dataframe.

        Returns:
            List of column names that should be datetime.
        """
        datetime_cols = []

        for col in df.select_dtypes(include=["object"]).columns:
            try:
                pd.to_datetime(df[col], errors="coerce")
                if df[col].apply(lambda x: str(x).__len__()).mean() > 8:
                    datetime_cols.append(col)
            except Exception:
                pass

        return datetime_cols

    @staticmethod
    def clean_whitespace(df: pd.DataFrame) -> pd.DataFrame:
        """
        Clean whitespace in string columns.

        Args:
            df: Input dataframe.

        Returns:
            Dataframe with whitespace cleaned.
        """
        result = df.copy()

        for col in result.select_dtypes(include=["object"]).columns:
            result[col] = result[col].apply(
                lambda x: x.strip() if isinstance(x, str) else x
            )

        return result

    @staticmethod
    def comprehensive_clean(df: pd.DataFrame) -> pd.DataFrame:
        """
        Apply comprehensive cleaning pipeline.

        Args:
            df: Input dataframe.

        Returns:
            Cleaned dataframe.
        """
        logger.info("Starting comprehensive data cleaning")
        result = df.copy()

        # Remove duplicates
        result = DataCleaner.remove_duplicates(result)

        # Clean whitespace
        result = DataCleaner.clean_whitespace(result)

        # Convert data types
        result = DataCleaner.convert_data_types(result)

        logger.info("Data cleaning completed")
        return result

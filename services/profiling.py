"""Data profiling service."""

import logging
from typing import Dict, Any
import pandas as pd
import numpy as np

logger = logging.getLogger(__name__)


class DataProfiler:
    """Generate comprehensive data profiles for datasets."""

    @staticmethod
    def profile_dataframe(df: pd.DataFrame) -> Dict[str, Any]:
        """
        Generate a comprehensive profile of a dataframe.

        Args:
            df: The dataframe to profile.

        Returns:
            Dictionary containing profile information.
        """
        if df.empty:
            return {
                "rows": 0,
                "columns": 0,
                "error": "Dataset is empty",
            }

        profile = {
            "rows": len(df),
            "columns": len(df.columns),
            "column_names": list(df.columns),
            "column_types": df.dtypes.astype(str).to_dict(),
            "missing_values": df.isnull().sum().to_dict(),
            "missing_percentage": (df.isnull().sum() / len(df) * 100).round(2).to_dict(),
            "duplicate_rows": df.duplicated().sum(),
            "duplicate_percentage": round(
                df.duplicated().sum() / len(df) * 100, 2
            ),
            "numerical_columns": df.select_dtypes(include=[np.number]).columns.tolist(),
            "categorical_columns": df.select_dtypes(
                include=["object", "category"]
            ).columns.tolist(),
            "datetime_columns": df.select_dtypes(include=["datetime64"]).columns.tolist(),
            "memory_usage_mb": round(df.memory_usage(deep=True).sum() / 1024**2, 2),
        }

        # Numerical statistics
        numerical_stats = {}
        for col in profile["numerical_columns"]:
            numerical_stats[col] = {
                "count": int(df[col].count()),
                "mean": float(df[col].mean()),
                "median": float(df[col].median()),
                "std": float(df[col].std()),
                "min": float(df[col].min()),
                "max": float(df[col].max()),
                "q25": float(df[col].quantile(0.25)),
                "q75": float(df[col].quantile(0.75)),
            }
        profile["numerical_stats"] = numerical_stats

        # Categorical statistics
        categorical_stats = {}
        for col in profile["categorical_columns"]:
            categorical_stats[col] = {
                "unique": int(df[col].nunique()),
                "top_value": str(df[col].mode()[0]) if not df[col].mode().empty else "N/A",
                "top_count": int(df[col].value_counts().iloc[0]) if not df[col].value_counts().empty else 0,
            }
        profile["categorical_stats"] = categorical_stats

        return profile

    @staticmethod
    def identify_data_quality_issues(df: pd.DataFrame) -> Dict[str, list]:
        """
        Identify data quality issues in the dataframe.

        Args:
            df: The dataframe to analyze.

        Returns:
            Dictionary of identified issues.
        """
        issues = {
            "excessive_missing": [],
            "constant_columns": [],
            "high_cardinality": [],
            "potential_duplicates": [],
        }

        # Excessive missing values (>50%)
        for col in df.columns:
            missing_pct = df[col].isnull().sum() / len(df) * 100
            if missing_pct > 50:
                issues["excessive_missing"].append({
                    "column": col,
                    "missing_percentage": round(missing_pct, 2)
                })

        # Constant columns
        for col in df.columns:
            if df[col].nunique() == 1:
                issues["constant_columns"].append(col)

        # High cardinality categorical columns
        for col in df.select_dtypes(include=["object"]).columns:
            unique_ratio = df[col].nunique() / len(df)
            if unique_ratio > 0.9:
                issues["high_cardinality"].append({
                    "column": col,
                    "unique_ratio": round(unique_ratio, 2)
                })

        # Potential duplicates
        dup_count = df.duplicated().sum()
        if dup_count > 0:
            issues["potential_duplicates"] = [
                f"{dup_count} duplicate rows detected"
            ]

        return issues

    @staticmethod
    def get_schema_info(df: pd.DataFrame, max_rows: int = 5) -> str:
        """
        Get formatted schema information for the dataframe.

        Args:
            df: The dataframe.
            max_rows: Number of sample rows to include.

        Returns:
            Formatted schema string.
        """
        schema_parts = [
            f"Total Rows: {len(df)}",
            f"Total Columns: {len(df.columns)}",
            "",
            "Columns and Types:",
        ]

        for col in df.columns:
            dtype = df[col].dtype
            null_count = df[col].isnull().sum()
            unique_count = df[col].nunique()
            schema_parts.append(
                f"  - {col}: {dtype} (null: {null_count}, unique: {unique_count})"
            )

        schema_parts.extend(["", "Sample Data:"])
        schema_parts.append(df.head(max_rows).to_string())

        return "\n".join(schema_parts)

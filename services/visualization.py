"""Visualization service using Plotly."""

import logging
from typing import Optional, Dict, Any
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

logger = logging.getLogger(__name__)


class Visualizer:
    """Generate visualizations for analysis results."""

    @staticmethod
    def suggest_and_create_visualization(
        result: Any, question: str
    ) -> Optional[Dict[str, Any]]:
        """
        Suggest appropriate visualization for the result and create it.

        Args:
            result: The analysis result (Series, DataFrame, list, etc.)
            question: The original user question.

        Returns:
            Dictionary with visualization info or None if visualization not appropriate.
        """
        try:
            # Handle pandas Series
            if isinstance(result, pd.Series):
                if len(result) <= 10:
                    return Visualizer._create_bar_chart(result, question)
                elif result.index.dtype == "datetime64[ns]":
                    return Visualizer._create_line_chart(result, question)
                else:
                    return Visualizer._create_bar_chart(result, question)

            # Handle pandas DataFrame
            elif isinstance(result, pd.DataFrame):
                if len(result.columns) == 1 and len(result) <= 10:
                    return Visualizer._create_bar_chart(
                        result.iloc[:, 0], question
                    )
                elif len(result.columns) == 2:
                    return Visualizer._create_scatter_plot(result, question)
                else:
                    return None

            # Handle list of dicts
            elif isinstance(result, list) and len(result) > 0:
                if isinstance(result[0], dict):
                    df = pd.DataFrame(result)
                    if len(df.columns) >= 1:
                        return Visualizer._create_bar_chart(
                            df.iloc[:, 0], question
                        )

            return None

        except Exception as e:
            logger.error(f"Failed to create visualization: {e}")
            return None

    @staticmethod
    def _create_bar_chart(
        data: pd.Series, title: str
    ) -> Dict[str, Any]:
        """Create a bar chart."""
        try:
            fig = go.Figure(
                data=[go.Bar(x=data.index, y=data.values)]
            )
            fig.update_layout(
                title=title,
                xaxis_title="Category",
                yaxis_title="Value",
                hovermode="x unified",
                height=500,
            )
            return {
                "type": "bar",
                "figure": fig,
                "title": title,
            }
        except Exception as e:
            logger.error(f"Failed to create bar chart: {e}")
            return None

    @staticmethod
    def _create_line_chart(
        data: pd.Series, title: str
    ) -> Dict[str, Any]:
        """Create a line chart."""
        try:
            fig = go.Figure(
                data=[go.Scatter(x=data.index, y=data.values, mode="lines")]
            )
            fig.update_layout(
                title=title,
                xaxis_title="Date",
                yaxis_title="Value",
                hovermode="x unified",
                height=500,
            )
            return {
                "type": "line",
                "figure": fig,
                "title": title,
            }
        except Exception as e:
            logger.error(f"Failed to create line chart: {e}")
            return None

    @staticmethod
    def _create_scatter_plot(
        data: pd.DataFrame, title: str
    ) -> Dict[str, Any]:
        """Create a scatter plot."""
        try:
            if len(data.columns) < 2:
                return None

            x_col = data.columns[0]
            y_col = data.columns[1]

            fig = go.Figure(
                data=[go.Scatter(
                    x=data[x_col],
                    y=data[y_col],
                    mode="markers",
                )]
            )
            fig.update_layout(
                title=title,
                xaxis_title=str(x_col),
                yaxis_title=str(y_col),
                hovermode="closest",
                height=500,
            )
            return {
                "type": "scatter",
                "figure": fig,
                "title": title,
            }
        except Exception as e:
            logger.error(f"Failed to create scatter plot: {e}")
            return None

    @staticmethod
    def create_histogram(data: pd.Series, title: str) -> Dict[str, Any]:
        """Create a histogram."""
        try:
            fig = go.Figure(
                data=[go.Histogram(x=data, nbinsx=30)]
            )
            fig.update_layout(
                title=title,
                xaxis_title="Value",
                yaxis_title="Frequency",
                height=500,
            )
            return {
                "type": "histogram",
                "figure": fig,
                "title": title,
            }
        except Exception as e:
            logger.error(f"Failed to create histogram: {e}")
            return None

    @staticmethod
    def create_box_plot(data: pd.DataFrame, title: str) -> Dict[str, Any]:
        """Create a box plot."""
        try:
            fig = go.Figure()
            for col in data.columns:
                fig.add_trace(go.Box(y=data[col], name=str(col)))
            fig.update_layout(
                title=title,
                yaxis_title="Value",
                height=500,
            )
            return {
                "type": "box",
                "figure": fig,
                "title": title,
            }
        except Exception as e:
            logger.error(f"Failed to create box plot: {e}")
            return None

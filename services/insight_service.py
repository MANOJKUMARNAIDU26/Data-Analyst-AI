"""Service for generating business insights from analysis results."""

import logging
from typing import Optional, List
from services.llm_service import LLMService

logger = logging.getLogger(__name__)


class InsightGenerator:
    """Generate business insights from analysis results."""

    def __init__(self):
        """Initialize the insight generator."""
        self.llm_service = LLMService()

    def generate_insights(
        self, question: str, result: str
    ) -> Optional[List[str]]:
        """
        Generate business insights from an analysis result.

        Args:
            question: The original user question.
            result: String representation of the analysis result.

        Returns:
            List of insight strings or None if generation fails.
        """
        try:
            logger.info("Generating insights for result")
            insights_text = self.llm_service.generate_insights(question, result)

            # Parse insights from bullet list
            insights = []
            for line in insights_text.split("\n"):
                line = line.strip()
                if line and line.startswith("•"):
                    insights.append(line[2:].strip())
                elif line and line.startswith("-"):
                    insights.append(line[2:].strip())
                elif line and line[0].isdigit() and "." in line[:2]:
                    insights.append(line[2:].strip())

            return insights if insights else [insights_text]

        except Exception as e:
            logger.error(f"Failed to generate insights: {e}")
            return None

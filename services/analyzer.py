"""Data analyzer service for executing generated code."""

import logging
from typing import Tuple, Any, Optional
import pandas as pd
from services.llm_service import LLMService
from services.profiling import DataProfiler
from utils.security import SafeCodeExecutor

logger = logging.getLogger(__name__)


class DataAnalyzer:
    """Execute analysis on dataframes based on natural language questions."""

    def __init__(self):
        """Initialize the analyzer with LLM service."""
        self.llm_service = LLMService()
        self.code_executor = SafeCodeExecutor()

    def analyze(
        self, question: str, df: pd.DataFrame
    ) -> Tuple[bool, Any, str, Optional[str]]:
        """
        Analyze a question about the dataframe.

        Args:
            question: User's natural language question.
            df: The dataframe to analyze.

        Returns:
            Tuple of (success, result, code, error_message)
        """
        try:
            # Get schema information
            schema_info = DataProfiler.get_schema_info(df)

            # Generate code
            logger.info(f"Generating code for question: {question}")
            code = self.llm_service.generate_code(
                question, schema_info, df.head().to_string()
            )
            code = self._clean_code(code)

            if not code:
                return False, None, "", "Failed to generate analysis code"

            logger.debug(f"Generated code:\n{code}")

            # Execute code safely
            logger.info("Executing generated code")
            result = self.code_executor.execute(code, {"df": df})

            if result is None:
                return False, None, code, "Code execution returned no result"

            return True, result, code, None

        except Exception as e:
            error_msg = str(e)
            logger.error(f"Analysis failed: {error_msg}")
            return False, None, "", error_msg

    def _clean_code(self, code: str) -> str:
        """
        Clean generated code by removing markdown formatting.

        Args:
            code: Raw generated code.

        Returns:
            Cleaned code.
        """
        # Remove markdown code blocks
        if "```python" in code:
            code = code.split("```python")[1].split("```")[0]
        elif "```" in code:
            code = code.split("```")[1].split("```")[0]

        return code.strip()

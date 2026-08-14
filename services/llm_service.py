"""LLM Service for interacting with language models."""

import logging
from typing import Optional
from config.settings import settings

logger = logging.getLogger(__name__)


class LLMService:
    """Service for LLM interactions using LangChain."""

    def __init__(self):
        """Initialize the LLM service with configured provider."""
        self.provider = settings.llm_provider
        self.llm = None
        self._initialize_llm()

    def _initialize_llm(self):
        """Initialize the LLM based on configured provider."""
        try:
            if self.provider == "gemini":
                self._init_gemini()
            elif self.provider == "openai":
                self._init_openai()
            else:
                raise ValueError(f"Unknown LLM provider: {self.provider}")
            logger.info(f"LLM initialized: {self.provider} - {settings.model_name}")
        except Exception as e:
            logger.error(f"Failed to initialize LLM: {e}")
            raise

    def _init_gemini(self):
        """Initialize Google Gemini LLM."""
        if not settings.google_api_key:
            raise ValueError("GOOGLE_API_KEY is required for Gemini provider")

        try:
            from langchain_google_genai import ChatGoogleGenerativeAI

            self.llm = ChatGoogleGenerativeAI(
                model=settings.model_name,
                google_api_key=settings.google_api_key,
                temperature=0.7,
                convert_system_message_to_human=True,
            )
        except ImportError:
            raise ImportError(
                "langchain-google-genai is required. Install with: pip install langchain-google-genai"
            )

    def _init_openai(self):
        """Initialize OpenAI LLM."""
        if not settings.openai_api_key:
            raise ValueError("OPENAI_API_KEY is required for OpenAI provider")

        try:
            from langchain_openai import ChatOpenAI

            self.llm = ChatOpenAI(
                model=settings.model_name,
                api_key=settings.openai_api_key,
                temperature=0.7,
            )
        except ImportError:
            raise ImportError(
                "langchain-openai is required. Install with: pip install langchain-openai"
            )

    def call_llm(self, prompt: str, temperature: float = 0.7) -> str:
        """
        Call the LLM with a prompt.

        Args:
            prompt: The prompt to send to the LLM.
            temperature: Sampling temperature.

        Returns:
            The LLM response.
        """
        if not self.llm:
            raise RuntimeError("LLM not initialized")

        try:
            response = self.llm.invoke(prompt)
            return response.content
        except Exception as e:
            logger.error(f"LLM call failed: {e}")
            raise

    def analyze_question(self, question: str, schema_info: str) -> str:
        """
        Analyze a user question given dataset schema information.

        Args:
            question: User's natural language question.
            schema_info: Information about the dataset schema.

        Returns:
            Analysis prompt response.
        """
        prompt = f"""You are a data analyst. Given the following dataset schema and a user question, 
analyze what kind of analysis would be most appropriate.

Dataset Schema:
{schema_info}

User Question:
{question}

Provide a brief analysis approach (2-3 sentences) of what data operations would answer this question.
"""
        return self.call_llm(prompt)

    def generate_code(self, question: str, schema_info: str, sample_data: str) -> str:
        """
        Generate Pandas code to answer a user question.

        Args:
            question: User's natural language question.
            schema_info: Information about the dataset schema.
            sample_data: Sample rows from the dataset.

        Returns:
            Python/Pandas code as a string.
        """
        prompt = f"""You are an expert Python data analyst. Generate ONLY Python code using pandas to answer this question.

Important Rules:
- Use variable 'df' for the dataframe
- Assign the final result to 'result'
- For visualizable results (lists, series, dataframes), also assign to 'chart_data'
- Do NOT import any libraries (pandas is already imported as pd)
- Do NOT access files, networks, or external systems
- Keep code concise and efficient

Dataset Schema:
{schema_info}

Sample Data (first 5 rows):
{sample_data}

User Question:
{question}

Generate the Python code:"""
        return self.call_llm(prompt)

    def generate_insights(self, question: str, result: str) -> str:
        """
        Generate business insights from analysis results.

        Args:
            question: The original user question.
            result: String representation of the analysis result.

        Returns:
            Business insights.
        """
        prompt = f"""You are a business analyst. Based on the analysis result below, generate 3-5 concise, 
actionable business insights. Only discuss information supported by the result. Do not hallucinate or add 
external knowledge.

Original Question:
{question}

Analysis Result:
{result}

Generate business insights as a bullet list:"""
        return self.call_llm(prompt)

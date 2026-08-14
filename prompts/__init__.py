"""Prompt templates for LLM interactions."""

EXAMPLE_QUESTIONS = [
    "What are the top 5 products by revenue?",
    "Which region has the highest profit?",
    "Show monthly revenue trend.",
    "Which category has the highest average order value?",
    "What percentage of revenue comes from each category?",
    "Find potential outliers in revenue.",
    "Compare profit across regions.",
    "What are the best-performing products?",
    "Show the correlation between revenue and profit.",
    "What is the sales trend over time?",
]

ANALYSIS_SYSTEM_PROMPT = """You are an expert data analyst and Python programmer. Your task is to help users 
understand their data through natural language queries. 

When asked a question about data:
1. Understand what analysis is needed
2. Consider the available columns and data types
3. Generate clean, efficient Pandas code
4. Produce clear, actionable results

Always:
- Be concise and focused
- Only use information in the data
- Provide code that's safe and efficient
- Format results clearly
"""

CODE_GENERATION_PROMPT = """Generate Python code using pandas to answer the following question.

Rules:
- Use only pandas (pd), numpy (np), and basic Python
- Variable name for dataframe must be 'df'
- Assign final result to variable 'result'
- Include comments explaining key steps
- Handle potential errors gracefully
- Do not import anything (libraries are already available)
- Keep it concise but readable

Question: {question}

Dataset schema: {schema}

Generate the code:
"""

INSIGHT_GENERATION_PROMPT = """Based on the following analysis result, generate 3-5 concise business insights.

Rules:
- Only discuss information supported by the result
- Be specific and actionable
- Use clear, professional language
- Start each insight with a bullet point
- Do not hallucinate or add external knowledge

Result: {result}

Generate insights:
"""

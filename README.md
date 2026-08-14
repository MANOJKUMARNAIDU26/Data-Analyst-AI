# 📊 Data Analyst AI

**Intelligent CSV Analytics & Insight Generation Platform**

An LLM-powered data analysis application that enables users to query CSV datasets using natural language and automatically generate, execute, and visualize Pandas-based analytical workflows.

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.11+-green)
![License](https://img.shields.io/badge/license-MIT-blue)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Problem Statement](#problem-statement)
- [Features](#features)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Environment Variables](#environment-variables)
- [Running Locally](#running-locally)
- [Example Queries](#example-queries)
- [RAG Architecture](#rag-architecture)
- [Security Considerations](#security-considerations)
- [Testing](#testing)
- [Future Enhancements](#future-enhancements)
- [Resume Description](#resume-description)
- [Author](#author)

---

## Overview

Data Analyst AI is a production-grade application that bridges the gap between non-technical business users and sophisticated data analysis. It allows users to upload CSV files and ask natural language questions about their data, automatically generating and executing safe Pandas analysis code.

The platform combines:
- **Automatic Data Profiling** - Understand your data quality instantly
- **Natural Language Interface** - Ask questions the way you think
- **AI-Powered Code Generation** - LLMs generate analysis code
- **Secure Execution** - Sandboxed code execution with restricted permissions
- **Auto-Visualization** - Intelligent chart selection and rendering
- **Business Insights** - AI-generated summaries of findings
- **Conversation Memory** - Follow-up questions and context awareness

---

## Problem Statement

### The Challenge

Business users often need to analyze data but face barriers:
1. **Technical Complexity** - SQL/Python expertise required
2. **Time Constraints** - Manual analysis is slow
3. **Insight Generation** - Interpreting results is time-consuming
4. **Domain Expertise Gap** - Data scientists aren't always available

### The Solution

Data Analyst AI democratizes data analysis by:
- Converting natural language to automated analysis
- Requiring no SQL or Python knowledge
- Providing instant insights and visualizations
- Maintaining data security through sandboxed execution
- Supporting follow-up questions through conversation history

---

## Features

### ✅ Core Capabilities

- **📤 CSV Upload & Validation**
  - UTF-8 and various delimiter support
  - File size validation (configurable max)
  - Empty file detection
  - Detailed error messages

- **📊 Automatic Data Profiling**
  - Row and column counts
  - Data type detection
  - Missing value analysis
  - Duplicate identification
  - Statistical summaries (mean, median, std, quartiles)

- **⚠️ Data Quality Assessment**
  - Missing value percentages by column
  - Constant column detection
  - High cardinality identification
  - Duplicate row flagging
  - Quality score calculation

- **🧹 Data Cleaning Utilities**
  - Remove duplicates
  - Handle missing values (drop, fill, interpolate)
  - Auto-convert data types
  - Clean whitespace
  - Detect datetime columns

- **🤖 Natural Language Analysis**
  - Ask questions about your data
  - LLM-powered question understanding
  - Automatic code generation
  - Schema-aware analysis
  - Multi-turn conversations with context

- **💻 Generated Code Execution**
  - Pandas/NumPy operations
  - Group-by aggregations
  - Time-series analysis
  - Statistical calculations
  - Custom Python logic

- **📈 Intelligent Visualization**
  - Auto-select chart type
  - Bar charts for categories
  - Line charts for time series
  - Scatter plots for correlations
  - Histograms for distributions
  - Interactive Plotly charts

- **💡 AI-Generated Insights**
  - Business-focused summaries
  - Pattern identification
  - Anomaly highlighting
  - Actionable recommendations

- **💬 Conversation History**
  - Multi-turn questions in one session
  - Context-aware follow-ups
  - Historical query review
  - Session management

- **🔐 Security**
  - Sandboxed code execution
  - AST-based security validation
  - Blocked dangerous imports
  - Controlled namespace
  - No file system access
  - No network access from generated code

- **📚 Optional RAG**
  - PDF/document upload
  - Vector embeddings
  - Similarity search
  - Hybrid question answering

---

## Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│               Streamlit Frontend                        │
│  ├─ File Upload Interface                              │
│  ├─ Data Preview & Profiling                           │
│  ├─ Natural Language Input                             │
│  └─ Results Display & Visualization                    │
└─────────────┬───────────────────────────────────────────┘
              │
┌─────────────▼───────────────────────────────────────────┐
│              Application Logic Layer                    │
│  ├─ LLM Service (Gemini/OpenAI)                        │
│  ├─ Data Analyzer                                      │
│  ├─ Data Profiler                                      │
│  ├─ Visualization Engine                               │
│  ├─ Insight Generator                                  │
│  └─ RAG Service (optional)                             │
└─────────────┬───────────────────────────────────────────┘
              │
┌─────────────▼───────────────────────────────────────────┐
│              Security & Utilities Layer                 │
│  ├─ Safe Code Executor                                 │
│  ├─ Data Cleaner                                       │
│  ├─ Validators                                         │
│  └─ Security Sandbox                                   │
└─────────────┬───────────────────────────────────────────┘
              │
┌─────────────▼───────────────────────────────────────────┐
│              Data Layer                                 │
│  ├─ Pandas DataFrames (in-memory)                      │
│  ├─ Session State                                      │
│  └─ Optional Vector Store (RAG)                        │
└─────────────────────────────────────────────────────────┘
```

### Analysis Pipeline

```
User CSV Upload
      ↓
Validation & Loading
      ↓
Automatic Profiling
      ↓
Quality Assessment
      ↓
User Asks Question
      ↓
Schema Extraction
      ↓
LLM Code Generation
      ↓
Security Validation
      ↓
Safe Execution
      ↓
Result Extraction
      ↓
Visualization
      ↓
Insight Generation
      ↓
Display to User
```

---

## Tech Stack

### Core Technologies

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Frontend** | Streamlit 1.32.2 | Web interface & real-time updates |
| **Language** | Python 3.11+ | Core application |
| **Data Processing** | Pandas 2.1.3 | DataFrame operations |
| **Numerical** | NumPy 1.24.3 | Array operations |
| **Visualization** | Plotly 5.18.0 | Interactive charts |

### AI/LLM Integration

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **LLM Framework** | LangChain 0.1.11 | LLM abstraction layer |
| **Gemini** | google-generativeai 0.3.0 | Google's LLM provider |
| **OpenAI** | openai 1.3.9 | OpenAI's LLM provider |
| **Embeddings** | sentence-transformers 2.2.2 | Text embeddings for RAG |

### Storage & Search

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Vector DB** | FAISS 1.7.4 | Local vector similarity search |
| **Document Processing** | PyMuPDF 1.23.8 | PDF extraction |
| **Configuration** | python-dotenv 1.0.0 | Environment management |

### Validation & Testing

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Config Validation** | Pydantic 2.5.0 | Type-safe configuration |
| **Testing** | pytest 7.4.3 | Unit testing framework |
| **Coverage** | pytest-cov 4.1.0 | Test coverage reporting |

---

## Project Structure

```
data-analyst-ai/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variables template
├── .gitignore                      # Git ignore rules
├── README.md                       # This file
│
├── config/
│   ├── __init__.py
│   └── settings.py                 # Configuration management
│
├── services/
│   ├── __init__.py
│   ├── llm_service.py             # LLM provider integration
│   ├── analyzer.py                 # Analysis orchestration
│   ├── profiling.py               # Data profiling
│   ├── visualization.py           # Chart generation
│   ├── insight_service.py         # Insight generation
│   └── rag_service.py             # Optional RAG functionality
│
├── utils/
│   ├── __init__.py
│   ├── security.py                # Sandboxed code execution
│   ├── data_cleaner.py            # Data cleaning utilities
│   └── validators.py              # Input validation
│
├── prompts/
│   └── __init__.py                # LLM prompt templates
│
├── tests/
│   ├── __init__.py
│   ├── test_profiling.py          # Profiling tests
│   ├── test_cleaning.py           # Cleaning tests
│   └── test_validation.py         # Security tests
│
├── data/
│   └── sample_sales.csv           # Sample dataset for testing
│
└── docs/
    └── architecture.md             # Detailed architecture documentation
```

---

## Installation

### Prerequisites

- Python 3.11 or higher
- pip package manager
- Virtual environment (recommended)

### Step 1: Clone Repository

```bash
cd d:\AI Project
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment

```bash
cp .env.example .env
```

Edit `.env` with your credentials:

```env
LLM_PROVIDER=gemini  # or openai
GOOGLE_API_KEY=your_key_here
MODEL_NAME=gemini-pro
LOG_LEVEL=INFO
MAX_UPLOAD_SIZE_MB=50
RAG_ENABLED=false
```

---

## Environment Variables

### LLM Configuration

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `LLM_PROVIDER` | Yes | `gemini` | LLM provider (gemini or openai) |
| `GOOGLE_API_KEY` | If Gemini | - | Google API key for Gemini |
| `OPENAI_API_KEY` | If OpenAI | - | OpenAI API key |
| `MODEL_NAME` | No | `gemini-pro` | Model name/version to use |

### Application Configuration

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `LOG_LEVEL` | No | `INFO` | Logging level (DEBUG/INFO/WARNING/ERROR) |
| `MAX_UPLOAD_SIZE_MB` | No | `50` | Maximum CSV file size in MB |
| `MAX_ROWS_FOR_PROFILING` | No | `10000` | Rows to use for profiling |
| `MAX_RESULT_ROWS` | No | `1000` | Maximum result rows to display |

### RAG Configuration

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `RAG_ENABLED` | No | `false` | Enable RAG document retrieval |
| `RAG_MODEL` | No | `sentence-transformers/all-MiniLM-L6-v2` | Embedding model |

---

## Running Locally

### Start the Application

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

### Application Interface

**Sidebar Navigation:**
- 📤 Upload Dataset - CSV file upload
- 📋 Dataset Information - Column details
- ⚠️ Data Quality - Quality metrics
- 🧹 Data Cleaning - Cleaning options

**Main Tabs:**
- **Data Preview** - First 20 rows and statistics
- **Data Quality** - Detailed quality report
- **Analysis** - Natural language question input
- **Chat History** - Previous questions and results

---

## Example Queries

The application includes suggested example questions covering common analysis scenarios:

### Sales & Revenue Analysis
```
"What are the top 5 products by revenue?"
"Which region has the highest profit?"
"What percentage of revenue comes from each category?"
```

### Trend & Comparison Analysis
```
"Show monthly revenue trend."
"Compare profit across regions."
"What is the sales trend over time?"
```

### Statistical Analysis
```
"Which category has the highest average order value?"
"Show the correlation between revenue and profit."
"Find potential outliers in revenue."
```

### Performance Analysis
```
"What are the best-performing products?"
```

### Custom Questions
Users can type any natural language question relevant to their data.

---

## RAG Architecture

### What is RAG?

Retrieval-Augmented Generation (RAG) combines document retrieval with LLM generation, enabling the system to answer questions informed by uploaded documents.

### RAG Pipeline

```
Document Upload
       ↓
Text Extraction (PDF/TXT/DOCX)
       ↓
Chunking & Preprocessing
       ↓
Embedding Generation (sentence-transformers)
       ↓
Vector Store Indexing (FAISS)
       ↓
User Question
       ↓
Embedding & Search
       ↓
Retrieved Context
       ↓
LLM + Context → Answer
```

### Hybrid Queries

RAG enables hybrid questions combining documents and data:

```
"According to the finance documentation, what is gross margin,
and what was our gross margin in March?"
```

The system:
1. Retrieves gross margin definition from documents (RAG)
2. Calculates March gross margin from data (Analysis)
3. Combines information into unified answer

### Enabling RAG

In `.env`:
```env
RAG_ENABLED=true
RAG_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Supported Document Types
- PDF (via PyMuPDF)
- Plain text (.txt)
- Extended support planned (DOCX, etc.)

---

## Security Considerations

### Code Execution Sandbox

The application implements a multi-layer security approach for generated code:

#### Layer 1: Static Analysis (AST Validation)
Before execution, the system parses code and checks for:
- Dangerous imports (os, sys, subprocess, socket, etc.)
- Blocked function calls (exec, eval, compile, open, etc.)
- Restricted attribute access

#### Layer 2: Namespace Restriction
Code executes in a restricted environment with:
- Limited built-in functions (no file I/O, network, process execution)
- No access to standard library
- Only Pandas and NumPy available
- DataFrame passed as controlled variable

#### Layer 3: Execution Context
- Isolated globals and locals
- No access to application state
- Timeout enforcement
- Error isolation

#### Blocked Operations
```
❌ File System Access     ✓ Pandas Operations
  - os.*                    - df.groupby()
  - pathlib.*               - df.merge()
  - glob.*                  - df.sort_values()
  - open()                  - df.apply()
                            - df.describe()

❌ Network Access         ✓ NumPy Operations
  - socket.*                - np.mean()
  - requests.*              - np.std()
  - urllib.*                - np.array()
                            - np.where()

❌ Code Manipulation      ✓ Basic Functions
  - eval()                  - abs(), len(), sum()
  - exec()                  - min(), max(), range()
  - compile()               - sorted(), enumerate()
  - __import__()            - map(), filter(), zip()
```

### Production Deployment

For production environments, additional security measures are recommended:

```
┌────────────────────────────────────┐
│    Application Container           │
│  (Data Analyst AI Application)     │
│                                    │
│  ┌──────────────────────────────┐  │
│  │  Generated Code Execution    │  │
│  │  (Subprocess, Timeout,       │  │
│  │   Resource Limits)           │  │
│  └──────────────────────────────┘  │
└────────────────────────────────────┘
          ↓
┌────────────────────────────────────┐
│  Sandboxed Execution Container     │
│  (Docker, Firecracker, or          │
│   Kubernetes Pod with Limits)      │
│                                    │
│  - No network access               │
│  - Limited CPU/Memory              │
│  - Read-only filesystem            │
│  - Process isolation               │
│  - Automatic cleanup               │
└────────────────────────────────────┘
```

### Recommended Production Setup

1. **Container Isolation**: Run generated code in Docker containers
2. **Resource Limits**: Set CPU, memory, and execution time limits
3. **Network Isolation**: No external network access
4. **Filesystem Sandbox**: Read-only mounts, temp space only
5. **Monitoring**: Log all code execution and results
6. **Audit Trail**: Track user questions and generated code
7. **Rate Limiting**: Prevent DoS attacks
8. **API Key Management**: Use secrets management services
9. **Input Validation**: Additional sanitization layers
10. **Regular Updates**: Keep LangChain, Pandas, and dependencies current

### Data Privacy

- Uploaded CSV files are not stored permanently by default
- Session data is in-memory only
- No data sent to external services except LLM API calls
- RAG embeddings stored locally only
- User conversations not persisted without explicit setup

---

## Testing

### Run All Tests

```bash
pytest
```

### Run Specific Test File

```bash
pytest tests/test_profiling.py
pytest tests/test_cleaning.py
pytest tests/test_validation.py
```

### Run with Coverage Report

```bash
pytest --cov=services --cov=utils --cov-report=html
```

### Test Categories

#### Data Profiling Tests (`test_profiling.py`)
- ✓ Correct shape detection
- ✓ Missing value counting
- ✓ Duplicate identification
- ✓ Column type detection
- ✓ Statistical calculations

#### Data Cleaning Tests (`test_cleaning.py`)
- ✓ Duplicate removal
- ✓ Missing value handling
- ✓ Type conversion
- ✓ Whitespace cleaning
- ✓ Datetime detection

#### Security Tests (`test_validation.py`)
- ✓ Safe code execution
- ✓ Blocked import rejection
- ✓ Dangerous function blocking
- ✓ CSV validation
- ✓ File size validation
- ✓ Question validation
- ✓ DataFrame validation

---

## Future Enhancements

### Short Term
- [ ] Database persistence for conversation history
- [ ] Export results to PDF/Excel reports
- [ ] Advanced RAG with custom document loaders
- [ ] More visualization types (heatmaps, dendrograms)
- [ ] Custom chart templates

### Medium Term
- [ ] Multi-user support with authentication
- [ ] Saved analysis templates
- [ ] Scheduled analysis and email reports
- [ ] Direct database connectors (SQL Server, PostgreSQL, MySQL)
- [ ] Real-time collaborative analysis
- [ ] Advanced filtering and drilling

### Long Term
- [ ] Custom model fine-tuning
- [ ] Automated insight scheduling
- [ ] Integration with BI tools (Tableau, Power BI)
- [ ] Mobile application
- [ ] API for programmatic access
- [ ] Advanced prediction and forecasting
- [ ] Anomaly detection engine
- [ ] Multi-file analysis and joins

---

## Resume Description

### Data Analyst AI — GenAI | Python, LangChain, Pandas, Streamlit

**Developed** an LLM-powered data analytics platform that enables users to query CSV datasets using natural language and automatically generates and executes Pandas-based analytical workflows.

**Implemented** automated dataset profiling, data-quality analysis, dynamic Plotly visualizations, conversational follow-up queries, and AI-generated business insights from analysis results.

**Integrated** optional RAG-based document retrieval and a controlled execution layer providing context-aware analytics while restricting unsafe LLM-generated operations through AST-based security validation and sandboxed execution.

**Engineered** multi-provider LLM support (Google Gemini and OpenAI), modular service architecture, comprehensive data cleaning utilities, and 25+ test cases covering profiling, security, and validation.

**Key Achievements:**
- Secure code execution sandbox blocking 15+ dangerous operations
- Multi-turn conversational context with session memory
- Automatic visualization selection based on result type
- 100% input validation and error handling
- Production-ready architecture with comprehensive logging

---

## Author

**Created by:** Data Analyst AI Development Team
**Date:** 2024
**Status:** Production Ready (v1.0.0)

---

## License

This project is provided as-is for educational and portfolio purposes.

---

## Contributing

Contributions, bug reports, and feature requests are welcome!

---

## Troubleshooting

### LLM Not Initializing

**Error:** `Failed to initialize LLM`

**Solutions:**
1. Check API key is correctly set in `.env`
2. Verify `LLM_PROVIDER` is set to `gemini` or `openai`
3. Test API key validity with LLM provider's test endpoint
4. Check network connectivity

### File Upload Fails

**Error:** `Error reading file`

**Solutions:**
1. Ensure file is valid CSV format
2. Check file is UTF-8 encoded
3. Verify file size is under `MAX_UPLOAD_SIZE_MB`
4. Try with sample_sales.csv to test functionality

### Code Execution Errors

**Error:** `Code execution failed: ...`

**Common Causes:**
1. Generated code references non-existent columns
2. Data type mismatch (string vs numeric)
3. Empty result or unexpected format
4. Security violation detected

**Fix:** Rephrase question more specifically

### Visualization Not Appearing

**Cause:** Result type not recognized as visualizable

**Solutions:**
1. Try a different question
2. Ensure result contains numeric data
3. Check for errors in execution output

---

## Getting Help

1. Check the example questions
2. Review the architecture documentation
3. Check application logs (LOG_LEVEL=DEBUG)
4. Verify configuration in `.env`
5. Run tests to validate setup

---

**Happy Analyzing! 📊**

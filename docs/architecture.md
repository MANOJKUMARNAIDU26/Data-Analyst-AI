# Data Analyst AI - Architecture Documentation

## Overview

Data Analyst AI is an intelligent CSV analytics platform that leverages Large Language Models (LLMs) to enable users to analyze datasets through natural language queries. The application automatically profiles data, generates analysis code, executes it safely, creates visualizations, and produces actionable business insights.

## Architecture Layers

### 1. **Frontend Layer** (Streamlit)
- **app.py**: Main user interface
- Handles file upload, data display, and user interactions
- Real-time session state management for conversation history
- Tab-based navigation for different analysis views

### 2. **Service Layer**
- **LLM Service** (`services/llm_service.py`)
  - Manages LLM provider initialization (Gemini/OpenAI)
  - Handles all interactions with language models
  - Isolated credentials management

- **Analyzer** (`services/analyzer.py`)
  - Orchestrates the analysis pipeline
  - Coordinates between code generation and execution
  - Error handling and result extraction

- **Data Profiler** (`services/profiling.py`)
  - Automatic dataset profiling
  - Quality issue detection
  - Schema information generation

- **Visualizer** (`services/visualization.py`)
  - Intelligent visualization selection
  - Plotly chart generation
  - Multi-chart type support

- **Insight Generator** (`services/insight_service.py`)
  - LLM-powered business insight generation
  - Result interpretation and summarization

- **RAG Service** (`services/rag_service.py`)
  - Document retrieval system (optional)
  - Vector store management
  - Context augmentation for hybrid queries

### 3. **Utility Layer**
- **Security** (`utils/security.py`)
  - Safe code execution sandbox
  - AST-based code analysis
  - Module/import blocking
  - Controlled global namespace

- **Data Cleaner** (`utils/data_cleaner.py`)
  - Duplicate removal
  - Missing value handling
  - Type conversion
  - Whitespace cleaning

- **Validators** (`utils/validators.py`)
  - CSV file validation
  - File size checking
  - Question validation
  - Input sanitization

### 4. **Configuration Layer**
- **Settings** (`config/settings.py`)
  - Environment variable management
  - Pydantic-based configuration
  - Default values
  - Provider configuration

## Data Flow

### Analysis Pipeline

```
User Question
    ↓
[Input Validation]
    ↓
[Schema Extraction]
    ↓
[LLM Code Generation]
    ↓
[Security Validation]
    ↓
[Safe Execution]
    ↓
[Result Extraction]
    ↓
[Visualization Selection]
    ↓
[Insight Generation]
    ↓
[Display Results]
```

### Session Flow

```
Upload CSV
    ↓
[File Validation]
    ↓
[Data Loading]
    ↓
[Automatic Profiling]
    ↓
[Quality Assessment]
    ↓
[Data Ready for Analysis]
    ↓
[User Asks Question]
    ↓
[Analysis Pipeline Triggered]
    ↓
[Results Stored in History]
```

## Security Architecture

### Code Execution Sandboxing

The application implements a multi-layer security approach:

1. **AST Analysis** - Static analysis before execution
   - Parse Python code into Abstract Syntax Tree
   - Identify dangerous imports and function calls
   - Reject code with security violations

2. **Namespace Restriction** - Limited execution environment
   - Whitelist of allowed built-in functions
   - No access to standard library dangerous modules
   - Only Pandas, NumPy provided

3. **Blocked Operations**
   - File system access (os, pathlib, glob)
   - Network access (socket, requests, urllib)
   - Process execution (subprocess, sys)
   - Code manipulation (eval, exec, compile, __import__)

4. **Execution Context**
   - Restricted global namespace
   - Limited local scope
   - DataFrame passed via controlled variable

## Key Components

### LLM Integration

- **Dual Provider Support**: Google Gemini and OpenAI-compatible
- **Credential Management**: Via environment variables
- **Fallback Handling**: Graceful error handling for API failures
- **Temperature Control**: Configurable sampling parameters

### Data Analysis Workflow

1. **Question Understanding**: LLM analyzes intent
2. **Schema Awareness**: LLM receives column info + sample data
3. **Code Generation**: LLM produces Pandas code
4. **Validation**: Security layer validates generated code
5. **Execution**: Code runs in safe environment
6. **Result Processing**: Extract and format results
7. **Visualization**: Auto-select appropriate chart type
8. **Insights**: LLM generates business insights

### Visualization System

- **Automatic Selection Logic**:
  - Single numeric series → Bar/Line chart
  - Two numeric columns → Scatter plot
  - Time series data → Line chart
  - Distributions → Histogram
  - Multiple numeric columns → Box plot

- **Chart Features**:
  - Responsive layout
  - Interactive hover info
  - Clear labels and legends
  - Plotly-based rendering

## Database and Storage

- **No Persistent Database**: Session-based operation
- **Session State**: Streamlit's st.session_state for conversation history
- **Temporary Uploads**: Optional file cleanup
- **RAG Vector Store**: Optional local vector database (Faiss/Chroma)

## Configuration Management

### Environment Variables

```
LLM_PROVIDER=gemini|openai
GOOGLE_API_KEY=<key>
OPENAI_API_KEY=<key>
MODEL_NAME=<model>
LOG_LEVEL=INFO|DEBUG|WARNING
MAX_UPLOAD_SIZE_MB=50
MAX_ROWS_FOR_PROFILING=10000
RAG_ENABLED=true|false
```

### Settings File

- Uses Pydantic for validation
- Loads from `.env` file
- Sensible defaults
- Type-safe access

## Testing Strategy

### Unit Tests
- **Profiling Tests**: Data profiling accuracy
- **Cleaning Tests**: Data transformation correctness
- **Security Tests**: Sandbox effectiveness

### Integration Points
- File upload → Loading → Profiling
- Question → Code Generation → Execution
- Results → Visualization → Insights

## Performance Considerations

### Caching
- LLM initialization caching (expensive)
- Profile data caching (computed once)
- Embedding caching for RAG (if enabled)

### Limitations
- CSV parsing limited by Streamlit upload size
- Large datasets profiled with sampling
- Code execution has implicit timeout
- LLM rate limits apply

## Deployment Considerations

### Development
- Local execution with development keys
- Debug logging enabled
- All features available

### Production
- Containerization recommended
- Environment-based configuration
- API key management via secrets service
- Generated code should run in isolated container/sandbox
- Rate limiting on analysis requests
- Audit logging for compliance

## Future Enhancement Possibilities

1. **Database Integration** - Persistent conversation history
2. **Advanced RAG** - Document upload and hybrid queries
3. **Caching Layer** - Cache similar analysis results
4. **Custom Algorithms** - User-defined analysis templates
5. **Export Features** - Report generation and scheduling
6. **Collaboration** - Shared workspaces
7. **API Layer** - REST API for programmatic access
8. **Advanced Visualizations** - Dashboard builder
9. **Data Connectors** - Direct database connections
10. **Authentication** - User management and access control

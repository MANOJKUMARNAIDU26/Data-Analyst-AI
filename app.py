"""Main Streamlit application for Data Analyst AI."""

import logging
import streamlit as st
import pandas as pd
from io import StringIO, BytesIO
import sys

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

# Import application modules
from config.settings import settings
from services.llm_service import LLMService
from services.analyzer import DataAnalyzer
from services.profiling import DataProfiler
from services.visualization import Visualizer
from services.insight_service import InsightGenerator
from services.rag_service import RAGService
from utils.validators import DataValidator
from utils.data_cleaner import DataCleaner
from prompts import EXAMPLE_QUESTIONS

# Page configuration
st.set_page_config(
    page_title="Data Analyst AI",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Initialize session state
if "uploaded_df" not in st.session_state:
    st.session_state.uploaded_df = None
if "original_df" not in st.session_state:
    st.session_state.original_df = None
if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []
if "profile_data" not in st.session_state:
    st.session_state.profile_data = None


def initialize_services():
    """Initialize AI services."""
    try:
        llm_service = LLMService()
        analyzer = DataAnalyzer()
        insight_generator = InsightGenerator()
        rag_service = RAGService()
        return llm_service, analyzer, insight_generator, rag_service
    except Exception as e:
        st.error(f"Failed to initialize services: {e}")
        logger.error(f"Service initialization failed: {e}")
        return None, None, None, None


def display_header():
    """Display application header."""
    st.markdown(
        """
    # 📊 Data Analyst AI
    **Intelligent CSV Analytics & Insight Generation Platform**
    
    Transform your CSV files into actionable business intelligence using AI-powered natural language analysis.
    """
    )
    st.markdown("---")


def display_dataset_upload():
    """Handle dataset upload in sidebar."""
    with st.sidebar:
        st.subheader("📤 Upload Dataset")

        uploaded_file = st.file_uploader(
            "Choose a CSV file",
            type=["csv"],
            help="Upload a CSV file to begin analysis",
        )

        if uploaded_file:
            # Validate file
            file_content = uploaded_file.read()
            is_valid, error = DataValidator.validate_file_size(len(file_content))

            if not is_valid:
                st.error(error)
                return

            is_valid, error = DataValidator.validate_csv_file(file_content)
            if not is_valid:
                st.error(error)
                return

            # Load dataframe
            try:
                df = pd.read_csv(BytesIO(file_content))
                st.session_state.original_df = df.copy()
                st.session_state.uploaded_df = df.copy()

                st.success(f"✅ File loaded successfully!")
                st.info(
                    f"📈 {len(df)} rows × {len(df.columns)} columns\n"
                    f"💾 Size: {len(file_content) / 1024:.1f} KB"
                )

                # Generate profile
                st.session_state.profile_data = DataProfiler.profile_dataframe(df)
                logger.info(
                    f"Loaded dataset: {len(df)} rows, {len(df.columns)} columns"
                )

            except Exception as e:
                st.error(f"Error loading file: {e}")
                logger.error(f"File loading error: {e}")


def display_dataset_info():
    """Display dataset information."""
    if st.session_state.uploaded_df is None:
        st.info("👆 Upload a CSV file to get started")
        return

    with st.sidebar:
        st.subheader("📋 Dataset Information")

        df = st.session_state.uploaded_df
        profile = st.session_state.profile_data

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Rows", profile["rows"])
        with col2:
            st.metric("Columns", profile["columns"])
        with col3:
            st.metric("Missing %", f"{sum(profile['missing_percentage'].values()) / len(profile['missing_percentage']):.1f}")

        st.markdown("**Columns:**")
        for col_name, col_type in profile["column_types"].items():
            st.caption(f"• {col_name} ({col_type})")


def display_data_quality():
    """Display data quality information."""
    if st.session_state.uploaded_df is None:
        return

    with st.sidebar:
        st.subheader("⚠️ Data Quality")

        profile = st.session_state.profile_data
        issues = DataProfiler.identify_data_quality_issues(st.session_state.uploaded_df)

        # Quality score
        quality_score = 100
        if profile["missing_percentage"]:
            quality_score -= min(sum(profile["missing_percentage"].values()) / len(profile["missing_percentage"]), 50)
        if issues["excessive_missing"]:
            quality_score -= 20
        if issues["constant_columns"]:
            quality_score -= 10

        st.metric("Quality Score", f"{max(0, quality_score):.0f}%")

        if issues["excessive_missing"]:
            with st.expander("⚠️ Excessive Missing Values"):
                for issue in issues["excessive_missing"]:
                    st.warning(f"{issue['column']}: {issue['missing_percentage']}%")

        if issues["constant_columns"]:
            with st.expander("🔒 Constant Columns"):
                for col in issues["constant_columns"]:
                    st.info(f"{col}")

        if issues["high_cardinality"]:
            with st.expander("📊 High Cardinality Columns"):
                for issue in issues["high_cardinality"]:
                    st.warning(f"{issue['column']}: {issue['unique_ratio']}")


def display_data_preview():
    """Display data preview."""
    if st.session_state.uploaded_df is None:
        return

    st.subheader("📊 Data Preview")

    col1, col2 = st.columns(2)

    with col1:
        st.write("**First 20 Rows:**")
        st.dataframe(st.session_state.uploaded_df.head(20), use_container_width=True)

    with col2:
        st.write("**Statistical Summary:**")
        profile = st.session_state.profile_data
        if profile["numerical_stats"]:
            stats_df = pd.DataFrame(profile["numerical_stats"]).T
            st.dataframe(stats_df, use_container_width=True)
        else:
            st.info("No numerical columns to summarize")


def display_data_cleaning():
    """Display data cleaning options."""
    if st.session_state.uploaded_df is None:
        return

    with st.expander("🧹 Data Cleaning Options"):
        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button("Remove Duplicates"):
                st.session_state.uploaded_df = DataCleaner.remove_duplicates(
                    st.session_state.uploaded_df
                )
                st.success("✅ Duplicates removed!")
                st.rerun()

        with col2:
            if st.button("Clean Whitespace"):
                st.session_state.uploaded_df = DataCleaner.clean_whitespace(
                    st.session_state.uploaded_df
                )
                st.success("✅ Whitespace cleaned!")
                st.rerun()

        with col3:
            if st.button("Convert Data Types"):
                st.session_state.uploaded_df = DataCleaner.convert_data_types(
                    st.session_state.uploaded_df
                )
                st.success("✅ Data types optimized!")
                st.rerun()

        if st.button("Reset to Original"):
            st.session_state.uploaded_df = st.session_state.original_df.copy()
            st.success("✅ Reset to original data!")
            st.rerun()


def display_analysis_section(analyzer, visualizer, insight_generator):
    """Display the main analysis section."""
    if st.session_state.uploaded_df is None:
        st.info("👆 Upload a CSV file to get started")
        return

    st.subheader("🤖 Ask Your Data")

    # Example questions
    with st.expander("💡 Example Questions"):
        cols = st.columns(2)
        for i, question in enumerate(EXAMPLE_QUESTIONS):
            with cols[i % 2]:
                if st.button(question, key=f"example_{i}"):
                    st.session_state.user_question = question
                    st.rerun()

    # User input
    col1, col2 = st.columns([4, 1])
    with col1:
        user_question = st.text_input(
            "Ask a question about your data:",
            placeholder="e.g., What are the top 5 products by revenue?",
            key="analysis_input",
        )

    with col2:
        analyze_button = st.button("🔍 Analyze", use_container_width=True)

    # Process question
    if analyze_button and user_question:
        is_valid, error = DataValidator.validate_question(user_question)
        if not is_valid:
            st.error(error)
            return

        with st.spinner("🔄 Analyzing your question..."):
            try:
                success, result, code, error_msg = analyzer.analyze(
                    user_question, st.session_state.uploaded_df
                )

                if success:
                    # Display result
                    st.success("✅ Analysis complete!")

                    # Tabs for result display
                    result_tab, code_tab, history_tab = st.tabs(
                        ["📊 Result", "💻 Code", "💬 Chat History"]
                    )

                    with result_tab:
                        st.write("**Result:**")
                        st.write(result)

                        # Visualization
                        viz_info = visualizer.suggest_and_create_visualization(
                            result, user_question
                        )
                        if viz_info:
                            st.subheader("📈 Visualization")
                            st.plotly_chart(
                                viz_info["figure"],
                                use_container_width=True,
                            )

                        # Insights
                        insights = insight_generator.generate_insights(
                            user_question, str(result)
                        )
                        if insights:
                            st.subheader("💡 Key Insights")
                            for insight in insights:
                                st.markdown(f"• {insight}")

                    with code_tab:
                        st.code(code, language="python")

                    with history_tab:
                        # Add to history
                        st.session_state.conversation_history.append({
                            "question": user_question,
                            "result": str(result),
                            "insights": insights,
                        })

                        st.write("**Conversation History:**")
                        for i, item in enumerate(
                            st.session_state.conversation_history
                        ):
                            with st.expander(
                                f"Q{i+1}: {item['question'][:50]}..."
                            ):
                                st.write(f"**Q:** {item['question']}")
                                st.write(f"**Result:** {item['result']}")
                                if item["insights"]:
                                    st.write("**Insights:**")
                                    for insight in item["insights"]:
                                        st.write(f"• {insight}")

                    logger.info(f"Analysis successful for question: {user_question}")

                else:
                    st.error(f"❌ Analysis failed: {error_msg}")
                    logger.error(f"Analysis error: {error_msg}")

            except Exception as e:
                st.error(f"❌ Unexpected error: {str(e)}")
                logger.error(f"Unexpected error during analysis: {e}")


def main():
    """Main application function."""
    display_header()

    # Initialize services
    llm_service, analyzer, insight_generator, rag_service = initialize_services()

    if not analyzer:
        st.error(
            "Failed to initialize AI services. Please check your configuration."
        )
        return

    visualizer = Visualizer()

    # Sidebar navigation
    display_dataset_upload()
    display_dataset_info()
    display_data_quality()

    # Main content tabs
    if st.session_state.uploaded_df is not None:
        tab1, tab2, tab3, tab4 = st.tabs(
            ["Data Preview", "Data Quality", "Analysis", "Chat History"]
        )

        with tab1:
            display_data_preview()
            display_data_cleaning()

        with tab2:
            st.subheader("📊 Detailed Data Quality Report")
            if st.session_state.profile_data:
                profile = st.session_state.profile_data

                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Total Rows", profile["rows"])
                with col2:
                    st.metric("Total Columns", profile["columns"])
                with col3:
                    st.metric("Duplicates", profile["duplicate_rows"])
                with col4:
                    st.metric("Memory Usage", f"{profile['memory_usage_mb']}MB")

                col1, col2 = st.columns(2)
                with col1:
                    st.write("**Missing Values by Column:**")
                    missing_df = pd.DataFrame({
                        "Column": profile["missing_values"].keys(),
                        "Missing": profile["missing_values"].values(),
                        "Percentage": profile["missing_percentage"].values(),
                    })
                    st.dataframe(missing_df, use_container_width=True)

                with col2:
                    st.write("**Column Types:**")
                    col_types_df = pd.DataFrame({
                        "Column": profile["column_types"].keys(),
                        "Type": profile["column_types"].values(),
                    })
                    st.dataframe(col_types_df, use_container_width=True)

        with tab3:
            display_analysis_section(analyzer, visualizer, insight_generator)

        with tab4:
            st.subheader("💬 Conversation History")
            if st.session_state.conversation_history:
                for i, item in enumerate(st.session_state.conversation_history):
                    with st.expander(f"Q{i+1}: {item['question'][:50]}..."):
                        st.write(f"**Question:** {item['question']}")
                        st.write(f"**Result:** {item['result']}")
                        if item["insights"]:
                            st.write("**Insights:**")
                            for insight in item["insights"]:
                                st.write(f"• {insight}")
                        if st.button("Delete", key=f"delete_{i}"):
                            st.session_state.conversation_history.pop(i)
                            st.rerun()
            else:
                st.info("No conversation history yet. Start by asking a question!")

    else:
        display_analysis_section(analyzer, visualizer, insight_generator)

    # Footer
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.caption("📊 Data Analyst AI v1.0")
    with col2:
        st.caption("🔒 All data processing happens locally")
    with col3:
        st.caption("⚡ Powered by LLMs and Pandas")


if __name__ == "__main__":
    main()

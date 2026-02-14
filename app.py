import streamlit as st
import os
from src.ai_copilot import AICopilot
from src.file_processor import FileProcessor
from src.exceptions import HealthcareCopilotError, ClinicalAIError, FileProcessingError
from src.logger import logger

# Page Configuration
st.set_page_config(
    page_title="Healthcare Copilot",
    page_icon="🩺",
    layout="wide"
)

# Initialize Session State
if 'transcript' not in st.session_state:
    st.session_state.transcript = ""
if 'analysis_results' not in st.session_state:
    st.session_state.analysis_results = {}
if 'uploader_key' not in st.session_state:
    st.session_state.uploader_key = 0

# Custom CSS for clinical aesthetics
st.markdown("""
<style>
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #007bff;
        color: white;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 24px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: rgba(255, 255, 255, 0.05);
        border-radius: 4px 4px 0px 0px;
        gap: 1px;
        padding-top: 10px;
        padding-bottom: 10px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #007bff;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# sidebar
with st.sidebar:
    st.title("🩺 Clinician Dashboard")
    st.divider()
    st.info("Ensuring HIPAA compliance with encrypted GenAI layer.")
    
    if st.button("Reset Session"):
        st.session_state.transcript = ""
        st.session_state.analysis_results = {}
        st.session_state.uploader_key += 1
        st.rerun()

# Main UI
st.title("Healthcare Copilot for Clinicians")
st.markdown("---")

col1, col2 = st.columns([1, 1.5], gap="large")

with col1:
    st.header("1. Upload Patient Data")
    st.write("Upload a document containing medical history and symptoms (.txt, .pdf)")
    
    # File Uploader
    uploaded_file = st.file_uploader(
        "Choose a clinical document", 
        type=["txt", "pdf"],
        key=f"uploader_{st.session_state.uploader_key}"
    )
    
    if uploaded_file:
        try:
            with st.spinner("Extracting text from file..."):
                processor = FileProcessor()
                st.session_state.transcript = processor.process_file(uploaded_file)
                st.success("File processed successfully!")
        except FileProcessingError as e:
            st.error(f"⚠️ {e.message}")
            logger.error(f"UI Error: {e}")
        except Exception as e:
            st.error("🩺 An unexpected system error occurred during file processing.")
            logger.critical(f"System Crash: {e}", exc_info=True)
                

with col2:
    st.header("2. AI Analysis & Copilot")
    
    if st.session_state.transcript:
        if st.button("🚀 Generate Clinical Insights"):
            try:
                with st.spinner("GenAI is analyzing clinical data..."):
                    copilot = AICopilot()
                    
                    results = {
                        "soap": copilot.generate_soap_summary(st.session_state.transcript),
                        "icd": copilot.suggest_icd_codes(st.session_state.transcript),
                        "rx": copilot.draft_prescriptions(st.session_state.transcript),
                        "patient": copilot.patient_friendly_explanation(st.session_state.transcript)
                    }
                    st.session_state.analysis_results = results
            except ClinicalAIError as e:
                st.error(f"🤖 AI Error: {e.message}")
                if e.model_error:
                    with st.expander("Technical details"):
                        st.code(e.model_error)
            except HealthcareCopilotError as e:
                st.warning(f"⚕️ Clinical Copilot Error: {e.message}")
            except Exception as e:
                st.error("🩺 An unexpected AI error occurred.")
                logger.critical(f"AI Crash: {e}", exc_info=True)
        
        if st.session_state.analysis_results:
            tab1, tab2, tab3, tab4 = st.tabs(["📋 SOAP Summary", "🏷️ ICD Codes", "💊 Prescriptions", "👨‍👩‍👧 Patient Guide"])
            
            with tab1:
                st.markdown(f"### SOAP Summary\n{st.session_state.analysis_results['soap']}")
            
            with tab2:
                st.markdown(f"### Suggested ICD Codes\n{st.session_state.analysis_results['icd']}")
                
            with tab3:
                st.markdown(f"### Draft Prescriptions\n{st.session_state.analysis_results['rx']}")
                
            with tab4:
                st.markdown(f"### Patient Explanation\n{st.session_state.analysis_results['patient']}")
    else:
        st.info("Upload a clinical document to start analysis.")

# Footer
st.markdown("---")
st.caption("Disclaimer: This tool is an AI assistant. All clinical decisions must be verified by a licensed professional.")

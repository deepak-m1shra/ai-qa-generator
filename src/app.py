import streamlit as st
import os
import zipfile
import io
from main import AutomationPipeline

# Page Config
st.set_page_config(
    page_title="AI Tester - AutoGen",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {font-size: 2.5rem; color: #4F8BF9;}
    .sub-header {font-size: 1.5rem; color: #555;}
</style>
""", unsafe_allow_html=True)

# Application Title
st.markdown('<div class="main-header">🤖 AI QA Automation Agent</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">JIRA -> Gherkin -> Python Semantic Generation</div>', unsafe_allow_html=True)
st.divider()

# -- Sidebar --
st.sidebar.title("Settings")
api_key_status = "✅ Connected" if os.getenv("GEMINI_API_KEY") else "❌ Missing Key"
st.sidebar.info(f"LLM Status: {api_key_status}")

if st.sidebar.button("Re-Ingest Knowledge Base"):
    pipeline = AutomationPipeline()
    pipeline.ingest_data()
    st.sidebar.success("Ingestion Complete!")

# -- Main Logic --

@st.cache_resource
def get_pipeline():
    """Cache the pipeline so we don't reload embeddings every interaction"""
    return AutomationPipeline()

pipeline = get_pipeline()

# Input Form
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("1. Requirement Input")
    jira_id = st.text_input("JIRA Ticket ID", value="JIRA-102")
    jira_summary = st.text_input("Summary", value="Implement Transaction History")
    jira_desc = st.text_area("Description", height=200, value="As a user, I want to view my past transactions so that I can track my spending.\n\nAC:\n1. Show list of last 10 transactions.\n2. Filter by date.")
    
    generate_btn = st.button("🚀 Generate Automation", type="primary")

# Output State
if 'gherkin_output' not in st.session_state:
    st.session_state['gherkin_output'] = ""
if 'code_output' not in st.session_state:
    st.session_state['code_output'] = ""

if generate_btn:
    with st.spinner("Analyzing requirements & retrieving context..."):
        # 1. Generate Gherkin
        jira_data = {
            "ticket_id": jira_id,
            "summary": jira_summary,
            "description": jira_desc
        }
        gherkin, context = pipeline.generate_test_case(jira_data)
        st.session_state['gherkin_output'] = gherkin
    
    with st.spinner("Generating Automation Code (with Self-Healing)..."):
        # 2. Generate Code
        code = pipeline.generate_automation_code(gherkin)
        st.session_state['code_output'] = code
        
    st.success("Generation Complete!")

# View Output
with col2:
    st.subheader("2. Generated Artifacts")
    
    tab1, tab2 = st.tabs(["📄 Feature File (Gherkin)", "🐍 Step Definitions (Python)"])
    
    with tab1:
        st.code(st.session_state['gherkin_output'], language="gherkin")
    
    with tab2:
        st.code(st.session_state['code_output'], language="python")

# -- Download --
if st.session_state['gherkin_output']:
    st.divider()
    st.subheader("3. Export")
    
    # Create Zip in memory
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "w") as zf:
        zf.writestr(f"{jira_id}.feature", st.session_state['gherkin_output'])
        zf.writestr("generated_steps.py", st.session_state['code_output'])
    
    st.download_button(
        label="⬇️ Download All Artifacts (ZIP)",
        data=zip_buffer.getvalue(),
        file_name=f"{jira_id}_automation.zip",
        mime="application/zip"
    )

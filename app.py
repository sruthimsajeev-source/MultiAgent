import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables FIRST before any other imports
load_dotenv()

from crewai import Crew, Process
from agents import create_agents
from tasks import create_tasks
import base64
import time

# --- Premium Layout & Styling ---
st.set_page_config(
    page_title="Jira-Playwright Multi-Agent Engine",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for that "First Prize" look
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&family=Inter:wght@300;400;600&display=swap');

    :root {
        --primary: #6366f1;
        --secondary: #10b981;
        --bg-dark: #0f172a;
        --card-bg: rgba(30, 41, 59, 0.7);
    }

    .stApp {
        background: radial-gradient(circle at top left, #0a192f, #112240, #020c1b);
        color: #e6f1ff;
    }
    .main {
        background: transparent;
        font-family: 'Inter', sans-serif;
    }

    h1, h2, h3 {
        font-family: 'Outfit', sans-serif;
        font-weight: 700;
        letter-spacing: -0.02em;
    }

    /* Glassmorphism Cards */
    .st-emotion-cache-12w0qpk {
        background: var(--card-bg);
        border-radius: 20px;
        backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 1.5rem;
    }

    .status-card {
        background: rgba(255, 255, 255, 0.03);
        border-radius: 12px;
        padding: 1.2rem;
        border: 1px solid rgba(255, 255, 255, 0.05);
        margin-bottom: 1rem;
        transition: all 0.3s ease;
    }

    .active-step {
        border-left: 5px solid var(--primary);
        background: rgba(99, 102, 241, 0.1);
        transform: translateX(10px);
    }

    .done-step {
        border-left: 5px solid var(--secondary);
    }

    /* Custom Button */
    .stButton>button {
        background: linear-gradient(135deg, #6366f1 0%, #a855f7 100%);
        color: white;
        border: none;
        padding: 0.8rem 2rem;
        border-radius: 12px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        width: 100%;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(99, 102, 241, 0.4);
    }

    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(99, 102, 241, 0.6);
    }

    /* Stats Badge */
    .stats-container {
        display: flex;
        gap: 1rem;
        margin-bottom: 2rem;
    }
    .stat-badge {
        background: rgba(255, 255, 255, 0.05);
        padding: 0.5rem 1rem;
        border-radius: 50px;
        font-size: 0.8rem;
        border: 1px solid rgba(255, 255, 255, 0.1);
        color: #94a3b8;
    }
    /* Tabs Visibility */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: transparent;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: rgba(255, 255, 255, 0.03);
        border-radius: 8px 8px 0 0;
        color: #94a3b8;
        padding: 10px 20px;
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-bottom: none;
    }
    .stTabs [aria-selected="true"] {
        background-color: rgba(99, 102, 241, 0.2) !important;
        color: white !important;
        border-bottom: 2px solid var(--primary) !important;
    }

    /* Code Block - Force Black Background */
    div[data-testid="stCodeBlock"], .stCodeBlock, div[data-testid="stCodeBlock"] pre {
        background-color: #000000 !important;
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
    }
    
    code {
        color: #10b981 !important; /* Emerald for code text */
    }

    /* Better Button Visibility */
    .stButton>button {
        background: linear-gradient(135deg, #6366f1 0%, #4338ca 100%);
        border: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    }
</style>
""", unsafe_allow_html=True)

# --- Top Banner & Metrics ---
st.markdown("<h1 style='text-align: center; color: white; margin-bottom:0;'>Jira &harr; Playwright</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #94a3b8; font-size: 1.2rem;'>Enterprise-Grade Multi-Agent QA Orchestration</p>", unsafe_allow_html=True)

cols_stats = st.columns(4)
stats_labels = [("👥 Agents", "4 Specialists"), ("🧠 Memory", "Contextual"), ("🚀 LLM", "Llama 3.3"), ("🛠️ Engine", "CrewAI")]
for i, (label, val) in enumerate(stats_labels):
    with cols_stats[i]:
        st.markdown(f"""
        <div style='text-align: center; background: rgba(255,255,255,0.03); padding: 10px; border-radius: 15px; border: 1px solid rgba(255,255,255,0.05);'>
            <div style='color: #64748b; font-size: 0.8rem;'>{label}</div>
            <div style='color: white; font-weight: 700;'>{val}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# --- Sidebar Configuration ---
with st.sidebar:
    st.image("https://thinkpalm.com/wp-content/uploads/2020/07/Thinkpalm-Logo.png", width=200) # Optional branding
    st.header("⚙️ Configuration")
    
    with st.expander("🔑 API Credentials", expanded=True):
        groq_api_key = st.text_input("Groq API Key", type="password", value=os.getenv("GROQ_API_KEY", ""))
        jira_url = st.text_input("Jira URL", value=os.getenv("JIRA_URL", "https://your-domain.atlassian.net"))
        jira_username = st.text_input("Jira Username", value=os.getenv("JIRA_USERNAME", ""))
        jira_api_token = st.text_input("Jira API Token", type="password", value=os.getenv("JIRA_API_TOKEN", ""))

    st.markdown("---")
    st.markdown("### ✨ UI Theme: Deep Space")
    st.markdown("Designed for **Thinkpalm Agentic AI Competition**")

# --- Main Interaction Logic ---
left_col, right_col = st.columns([1, 1.2], gap="large")

with left_col:
    st.markdown("### 🎫 Core Input")
    issue_id = st.text_input("Jira Issue Key", placeholder="e.g., IQPS-440", help="The unique identifier of your user story")
    
    st.markdown("### 📍 Capabilities")
    cap_html = """
    <div style='font-size: 0.9rem; color: #94a3b8;'>
        ✅ Real-time Jira Data Fetching<br>
        ✅ Automatic ADF-to-Text Conversion<br>
        ✅ BDD/Gherkin Test Strategy<br>
        ✅ Playwright Page Object Model Gen<br>
        ✅ Autonomous Code Review & Optimization
    </div>
    """
    st.markdown(cap_html, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    
    generate_btn = st.button("EXECUTE WORKFLOW")

with right_col:
    st.markdown("### 🛸 Activity Stream")
    progress_placeholder = st.empty()
    
    def update_activity(step):
        steps = [
            ("🔍", "Jira Discovery"),
            ("📝", "SDLC Analysis & BDD"),
            ("🖥️", "Software Engineering"),
            ("🛡️", "Security & QA Audit")
        ]
        
        html = ""
        for i, (icon, label) in enumerate(steps):
            cls = "status-card"
            status_text = "Waiting..."
            if i + 1 == step:
                cls += " active-step"
                status_text = "Processing..."
            elif i + 1 < step:
                cls += " done-step"
                status_text = "Verified ✅"
            
            html += f"""
            <div class='{cls}'>
                <div style='display: flex; justify-content: space-between;'>
                    <span style='font-weight: 600; color: white;'>{icon} {label}</span>
                    <span style='color: #94a3b8; font-size: 0.8rem;'>{status_text}</span>
                </div>
            </div>
            """
        progress_placeholder.markdown(html, unsafe_allow_html=True)

    update_activity(0)

if generate_btn:
    if not (groq_api_key and jira_url and jira_username and jira_api_token and issue_id):
        st.warning("Please ensure all configuration fields are complete.")
    else:
        # Load keys into env
        os.environ["GROQ_API_KEY"] = groq_api_key
        os.environ["JIRA_URL"] = jira_url
        os.environ["JIRA_USERNAME"] = jira_username
        os.environ["JIRA_API_TOKEN"] = jira_api_token
        
        config = {
            "groq_api_key": groq_api_key,
            "jira_url": jira_url,
            "jira_username": jira_username,
            "jira_api_token": jira_api_token
        }

        try:
            update_activity(1)
            time.sleep(0.5) # Small buffer for visual effect
            
            agents = create_agents(config)
            tasks = create_tasks(agents, issue_id)
            
            crew = Crew(
                agents=list(agents.values()),
                tasks=tasks,
                process=Process.sequential,
                memory=False,
                verbose=True
            )
            
            with st.status("🧠 Agents are strategizing...", expanded=False) as status:
                st.write("Fetching documentation from Jira...")
                # We update the visual activity manually as the blocking call works
                # In a more advanced version, we'd use task callbacks to update activity
                result = crew.kickoff()
                status.update(label="Workflow Finalized", state="complete")
            
            update_activity(5)
            st.balloons()
            
            st.markdown("### 📦 Generated Assets")
            ts1, ts2, ts3 = st.tabs(["📄 Requirements", "🛠️ Playwright Code", "📑 Final Audit"])
            
            with ts1:
                st.markdown(tasks[1].output.raw if hasattr(tasks[1], 'output') else "Wait for generation...")
            with ts2:
                st.code(tasks[3].output.raw if hasattr(tasks[3], 'output') else "// Generating codebase...", language="typescript")
            with ts3:
                st.markdown(result)
            
            st.markdown("#### 💾 Export Bundle")
            c1, c2 = st.columns(2)
            c1.download_button("Export BDD Scenarios (.md)", tasks[1].output.raw, f"{issue_id}_tests.md")
            c2.download_button("Export Test Script (.ts)", tasks[3].output.raw, f"{issue_id}.spec.ts")

        except Exception as e:
            st.error(f"Execution Error: {str(e)}")

# --- Footer ---
st.markdown("<br><br><p style='text-align: center; color: #475569; font-family: Outfit;'>Automating the future of QA • Version 1.0.0-PRO</p>", unsafe_allow_html=True)

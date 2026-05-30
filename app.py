import streamlit as st
import requests

# -----------------------------------------------------------------------------
# CONFIGURATION & CONSTANTS
# -----------------------------------------------------------------------------
GITHUB_USERNAME = "YOUR_GITHUB_USERNAME"  # <-- Replace with your GitHub username
PROJECT_REPO_NAME = "YOUR_AWS_DATA_ENG_REPO"  # <-- Replace with your specific repo name

# Set up page configuration
st.set_page_config(
    page_title="AWS Data Engineering Portfolio",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -----------------------------------------------------------------------------
# GITHUB API FETCH
# -----------------------------------------------------------------------------
@st.cache_data(ttl=3600)  # Cache data for 1 hour to optimize performance
def fetch_github_project(username, repo):
    api_url = f"https://api.github.com/repos/{username}/{repo}"
    try:
        response = requests.get(api_url)
        if response.status_code == 200:
            return response.json()
    except Exception:
        return None
    return None

repo_data = fetch_github_project(GITHUB_USERNAME, PROJECT_REPO_NAME)

# -----------------------------------------------------------------------------
# HEADER SECTION
# -----------------------------------------------------------------------------
st.title("⚡ Production-Grade AWS Data Engineering Portfolio")
st.subheader("Hi, I'm a Data Engineer specializing in Cloud Data Pipelines & AI Platform Architecture.")
st.write("This interactive showcase highlights an end-to-end data pipeline built using AWS best practices.")

st.markdown("---")

# -----------------------------------------------------------------------------
# FEATURED PROJECT SHOWCASE
# -----------------------------------------------------------------------------
if repo_data:
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header(f"🏗️ Featured Project: {repo_data['name'].replace('-', ' ').title()}")
        st.caption(f"💡 {repo_data['description']}")
        
        # Highlighting core architectural pillars for recruiters
        st.markdown("""
        ### Key Architectural Achievements:
        * **End-to-End Automation:** Built fully automated ETL/ELT pipelines with transactional consistency.
        * **Cost-Optimized Storage:** Implemented partitioned multi-tier storage strategies reducing query overhead.
        * **Performance Tuning:** Optimized data ingestion and transformation layers for low-latency delivery.
        """)
    
    with col2:
        st.markdown("### 📊 Repository Insights")
        st.metric(label="GitHub Stars ⭐", value=repo_data['stargazers_count'])
        st.metric(label="Forks 🍴", value=repo_data['forks_count'])
        st.markdown(f"[🔗 View Live GitHub Repository]({repo_data['html_url']})")

else:
    # Fallback layout if the GitHub API request fails or is offline
    st.warning("Could not dynamically load live GitHub statistics. Displaying pre-cached project highlights.")
    st.header("🏗️ Featured Project: End-to-End AWS Data Pipeline")

st.markdown("---")

# -----------------------------------------------------------------------------
# ARCHITECTURE & TECH STACK (Crucial for Recruiters)
# -----------------------------------------------------------------------------
st.header("🛠️ Pipeline Architecture & Technology Stack")

# Dynamic tabs to organize complex technical concepts cleanly
tab1, tab2, tab3 = st.tabs(["Data Ingestion & Flow", "Storage & Warehouse", "Compute & Transform"])

with tab1:
    st.subheader("Data Flow Engine")
    st.write("**Tech Stack:** Python, AWS Lambda, Amazon Kinesis")
    st.markdown("""
    * Designed modular **Python** scripts handling automated extraction and event-driven data streaming.
    * Leveraged **AWS Lambda** for lightweight, serverless compute to handle schema validation on the fly.
    """)

with tab2:
    st.subheader("Storage Layer & Data Lake")
    st.write("**Tech Stack:** Amazon S3, AWS Glue, Amazon Redshift / Snowflake")
    st.markdown("""
    * Engineered a raw-to-refined multi-tier lake layout inside **Amazon S3** using logical partitioning.
    * Maintained a dynamic data catalog using **AWS Glue** crawlers to ensure immediate query availability via **Amazon Athena**.
    """)

with tab3:
    st.subheader("Transformations & Optimization")
    st.write("**Tech Stack:** PySpark, SQL, AWS EMR")
    st.markdown("""
    * Utilized **PySpark** on optimized clusters for heavy schema flattening and complex aggregations.
    * Wrote highly performant **SQL** analytical models utilizing advanced indexing, distribution styles, and sorting keys.
    """)

st.markdown("---")

# -----------------------------------------------------------------------------
# CONTACT & RECRUITER CALL TO ACTION
# -----------------------------------------------------------------------------
st.header("🤝 Let's Connect")
st.write("Looking for a data engineer who understands cloud scale, pipeline reliability, and performance optimization?")

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("💼 **[Connect on LinkedIn](https://www.linkedin.com)**") # Replace with your link
with c2:
    st.markdown("💻 **[Explore GitHub Profile](https://github.com)**") # Replace with your link
with c3:
    st.markdown("📧 **Email:** available_on_request@example.com")
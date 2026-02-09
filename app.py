import streamlit as st
import os
import dspy
from dotenv import load_dotenv
from src.search_agent import GitHubSearcher
from src.analysis_agent import RepoSummarizer
from src.install_agent import AutoInstaller

# Load environment variables
load_dotenv()

# Configure DSPy (Mock or Real)
# If we have an API key, we use it. Otherwise, we might need a workaround or mock.
openai_api_key = os.getenv("OPENAI_API_KEY")
if openai_api_key:
    lm = dspy.OpenAI(model='gpt-3.5-turbo', api_key=openai_api_key)
    dspy.settings.configure(lm=lm)
else:
    st.warning("OPENAI_API_KEY not found. DSPy features will be limited or mocked.")

st.set_page_config(page_title="AI GitHub Analyst", page_icon="🤖", layout="wide")

st.title("🤖 AI GitHub Analyst & Auto-Installer")
st.markdown("""
This tool uses **AI Agents** to help you find, understand, and install GitHub repositories.
""")

# Sidebar for configuration
with st.sidebar:
    st.header("Configuration")
    github_token = os.getenv("GITHUB_TOKEN")
    if github_token:
        st.success("GitHub Token Detected ✅")
    else:
        st.error("GitHub Token Missing ❌")
        st.info("Please set GITHUB_TOKEN in your .env file.")
    
    st.divider()
    st.write("Using **DSPy** for Logic")
    st.write("Using **PyGithub** for Search")

# 1. Search Section
st.header("1. Search Repositories")
query = st.text_input("Describe what you are looking for:", placeholder="e.g. coding courses with machine learning")

if 'search_results' not in st.session_state:
    st.session_state.search_results = []

if st.button("Search"):
    if not query:
        st.warning("Please enter a query.")
    else:
        with st.spinner("Searching GitHub..."):
            searcher = GitHubSearcher(token=github_token)
            # In a real scenario, we'd use QueryRefiner here to optimize the query
            # refined_query = QueryRefiner()(query).github_search_query
            # st.info(f"Refined Query: {refined_query}")
            results = searcher.search(query)
            st.session_state.search_results = results
            if not results:
                st.info("No results found.")

# 2. Display Results
if st.session_state.search_results:
    st.header("2. Search Results")
    
    for i, repo in enumerate(st.session_state.search_results):
        with st.expander(f"📁 {repo['full_name']} (⭐ {repo['stars']})"):
            st.markdown(f"**Description:** {repo['description']}")
            st.markdown(f"**Language:** {repo['language']}")
            st.markdown(f"[View on GitHub]({repo['html_url']})")
            
            col1, col2 = st.columns(2)
            
            # Analyze Button
            if col1.button("Analyze Repo", key=f"analyze_{i}"):
                with st.spinner("Analyzing Repo (This uses AI)..."):
                    # Fetch README content
                    try:
                        # Re-init GitHub to get specific repo details
                        g = GitHubSearcher(token=github_token).g
                        gh_repo = g.get_repo(repo['full_name'])
                        readme = gh_repo.get_readme().decoded_content.decode("utf-8")
                        
                        # Get mock file structure (since we haven't cloned yet)
                        contents = gh_repo.get_contents("")
                        file_structure = [c.name for c in contents]
                        
                        # Run Analysis Agent
                        summarizer = RepoSummarizer()
                        # If no API key, we might fail here unless we mock or catch
                        if openai_api_key:
                            analysis = summarizer(readme_content=readme[:2000], file_structure=str(file_structure))
                            st.session_state[f"analysis_{i}"] = analysis
                        else:
                            st.error("OpenAI API Key required for AI Analysis.")
                            
                    except Exception as e:
                        st.error(f"Error analyzing repo: {e}")

            # Install Button
            if col2.button("Install Repo", key=f"install_{i}"):
                with st.spinner("Cloning & Installing..."):
                    installer = AutoInstaller(target_dir="./my_repos")
                    repo_path = installer.clone_repo(repo['clone_url'])
                    if repo_path:
                        st.success(f"Cloned to {repo_path}")
                        result = installer.install_dependencies(repo_path)
                        if result['status'] == 'success':
                            st.success(result['message'])
                        elif result['status'] == 'error':
                            st.error(f"Installation failed: {result['message']}")
                        else:
                            st.info(result['message'])
            
            # Show Analysis Result if available
            if f"analysis_{i}" in st.session_state:
                analysis = st.session_state[f"analysis_{i}"]
                st.info("### AI Summary")
                st.write(analysis.summary)
                st.divider()
                st.write("### Detailed Explanation")
                st.write(analysis.detailed_explanation)

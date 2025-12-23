import streamlit as st
from pathlib import Path

# Page config - must be first Streamlit command
st.set_page_config(
    page_title="CharismaAI - Interview Simulator",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Load custom CSS
def load_css():
    css_file = Path(__file__).parent / "styles.css"
    if css_file.exists():
        with open(css_file) as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

load_css()

# Initialize session state
def init_session_state():
    if 'page' not in st.session_state:
        st.session_state.page = 'landing'
    if 'resume_uploaded' not in st.session_state:
        st.session_state.resume_uploaded = False
    if 'resume_text' not in st.session_state:
        st.session_state.resume_text = ""
    if 'target_role' not in st.session_state:
        st.session_state.target_role = None
    if 'interview_started' not in st.session_state:
        st.session_state.interview_started = False
    if 'interview_complete' not in st.session_state:
        st.session_state.interview_complete = False
    if 'feedback_data' not in st.session_state:
        st.session_state.feedback_data = {}
    if 'drills_viewed' not in st.session_state:
        st.session_state.drills_viewed = []
    if 'current_question' not in st.session_state:
        st.session_state.current_question = ""
    if 'interview_duration' not in st.session_state:
        st.session_state.interview_duration = 0

init_session_state()

# Import pages
from pages import landing, practice, feedback, drills

# Page routing
def main():
    page = st.session_state.page
    
    if page == 'landing':
        landing.show()
    elif page == 'practice':
        practice.show()
    elif page == 'feedback':
        feedback.show()
    elif page == 'drills':
        drills.show()

if __name__ == "__main__":
    main()

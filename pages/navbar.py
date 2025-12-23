"""Navigation component for all pages"""
import streamlit as st

def show_navbar():
    """Display top navigation bar"""
    st.markdown("""
        <style>
        .navbar {{
            background: linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 100%);
            padding: 1rem 2rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
            border-bottom: 1px solid #2a2a2a;
            margin-bottom: 2rem;
            position: sticky;
            top: 0;
            z-index: 1000;
        }}
        
        .navbar-brand {{
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.5rem;
            font-weight: 700;
            color: #fff;
        }}
        
        .navbar-logo {{
            width: 30px;
            height: 30px;
            background: #ff6b35;
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.2rem;
        }}
        
        .navbar-links {{
            display: flex;
            gap: 2rem;
            align-items: center;
        }}
        
        .nav-link {{
            color: #a0a0a0;
            text-decoration: none;
            font-weight: 500;
            font-size: 1rem;
            transition: color 0.3s ease;
            cursor: pointer;
            padding: 0.5rem 1rem;
            border-radius: 8px;
        }}
        
        .nav-link:hover {{
            color: #ff6b35;
            background: rgba(255, 107, 53, 0.1);
        }}
        
        .nav-link.active {{
            color: #ff6b35;
            background: rgba(255, 107, 53, 0.15);
        }}
        
        .navbar-action {{
            display: flex;
            gap: 1rem;
        }}
        
        @media (max-width: 768px) {{
            .navbar {{
                flex-direction: column;
                gap: 1rem;
            }}
            
            .navbar-links {{
                gap: 1rem;
            }}
        }}
        </style>
        
        <div class="navbar">
            <div class="navbar-brand">
                <div class="navbar-logo">⚡</div>
                <span>CharismaAI</span>
            </div>
            <div class="navbar-links">
                <div class="nav-link {}" id="nav-home">Home</div>
                <div class="nav-link {}" id="nav-practice">Practice</div>
                <div class="nav-link {}" id="nav-feedback">Feedback</div>
                <div class="nav-link {}" id="nav-drills">Drills</div>
            </div>
        </div>
    """.format(
        'active' if st.session_state.page == 'landing' else '',
        'active' if st.session_state.page == 'practice' else '',
        'active' if st.session_state.page == 'feedback' else '',
        'active' if st.session_state.page == 'drills' else ''
    ), unsafe_allow_html=True)
    
    # Create invisible buttons for navigation
    col1, col2, col3, col4, col5 = st.columns([1, 1, 1, 1, 2])
    
    with col1:
        if st.button("🏠 Home", key="btn_home", use_container_width=True):
            st.session_state.page = 'landing'
            st.rerun()
    
    with col2:
        if st.button("🎯 Practice", key="btn_practice", use_container_width=True):
            st.session_state.page = 'practice'
            st.rerun()
    
    with col3:
        if st.button("📊 Feedback", key="btn_feedback", use_container_width=True):
            st.session_state.page = 'feedback'
            st.rerun()
    
    with col4:
        if st.button("🏋️ Drills", key="btn_drills", use_container_width=True):
            st.session_state.page = 'drills'
            st.rerun()
    
    st.markdown("<div style='margin-bottom: 2rem;'></div>", unsafe_allow_html=True)

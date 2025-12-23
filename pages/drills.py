"""Drills page for practice exercises"""
import streamlit as st
from utils.mock_data import get_drill_categories
import time
from pages.navbar import show_navbar

def show():
    # Page header
    st.markdown("""
        <div style='text-align: center; padding: 2rem 0 1rem 0;'>
            <h1>🏋️ Practice Drills</h1>
            <p style='font-size: 1.2rem; color: #a0a0a0;'>
                Targeted exercises to improve your interview performance
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Get drill categories
    drill_categories = get_drill_categories()
    
    # Category selection with tabs
    tabs = st.tabs([f"{cat['icon']} {cat['name']}" for cat in drill_categories])
    
    for idx, tab in enumerate(tabs):
        with tab:
            category = drill_categories[idx]
            
            st.markdown(f"""
                <div class='glass-card' style='background: rgba(255, 107, 53, 0.05); border: 1px solid rgba(255, 107, 53, 0.2); margin-bottom: 2rem;'>
                    <h3 style='color: #ff6b35; margin-bottom: 0.5rem;'>{category['name']}</h3>
                    <p style='color: #a0a0a0; font-size: 1.1rem; margin: 0;'>{category['description']}</p>
                </div>
            """, unsafe_allow_html=True)
            
            # Display drills for this category
            for drill_idx, drill in enumerate(category['drills']):
                with st.expander(f"📝 {drill['title']} ({drill['duration']})", expanded=(drill_idx == 0)):
                    st.markdown(f"""
                        <div style='padding: 1rem;'>
                            <h4 style='color: #fff; margin-bottom: 1rem;'>🎯 Technique</h4>
                            <p style='color: #a0a0a0; font-size: 1.05rem; line-height: 1.6; padding: 1rem; background: rgba(26, 26, 26, 0.8); border-radius: 10px; border-left: 3px solid #ff6b35;'>
                                {drill['technique']}
                            </p>
                            
                            <h4 style='color: #fff; margin: 1.5rem 0 1rem 0;'>✨ Benefit</h4>
                            <p style='color: #a0a0a0; font-size: 1.05rem; line-height: 1.6; padding: 1rem; background: rgba(0, 255, 127, 0.1); border-radius: 10px; border-left: 3px solid #00ff7f;'>
                                {drill['benefit']}
                            </p>
                        </div>
                    """, unsafe_allow_html=True)
                    
                    # Practice timer and controls
                    st.markdown("<div style='margin: 1.5rem 0;'></div>", unsafe_allow_html=True)
                    
                    col1, col2 = st.columns([2, 1])
                    
                    with col1:
                        # Timer control
                        timer_key = f"timer_{idx}_{drill_idx}"
                        if timer_key not in st.session_state:
                            st.session_state[timer_key] = False
                        
                        timer_button_col1, timer_button_col2 = st.columns(2)
                        with timer_button_col1:
                            if st.button(f"▶️ Start Practice", key=f"start_{idx}_{drill_idx}", use_container_width=True):
                                st.session_state[timer_key] = True
                                st.success(f"✅ Practice started! Focus for {drill['duration']}")
                        
                        with timer_button_col2:
                            if st.button(f"⏹️ Complete", key=f"stop_{idx}_{drill_idx}", use_container_width=True):
                                st.session_state[timer_key] = False
                                if f"drill_{idx}_{drill_idx}" not in st.session_state.drills_viewed:
                                    st.session_state.drills_viewed.append(f"drill_{idx}_{drill_idx}")
                                st.success("🎉 Great job! Drill completed!")
                    
                    with col2:
                        # Self-assessment checkbox
                        completed = st.checkbox(
                            "Mark as Completed",
                            key=f"complete_{idx}_{drill_idx}",
                            value=f"drill_{idx}_{drill_idx}" in st.session_state.drills_viewed
                        )
                        if completed and f"drill_{idx}_{drill_idx}" not in st.session_state.drills_viewed:
                            st.session_state.drills_viewed.append(f"drill_{idx}_{drill_idx}")
    
    st.markdown("<div style='margin: 3rem 0;'></div>", unsafe_allow_html=True)
    
    # Progress tracking
    total_drills = sum(len(cat['drills']) for cat in drill_categories)
    completed_drills = len(st.session_state.drills_viewed)
    progress = (completed_drills / total_drills * 100) if total_drills > 0 else 0
    
    st.markdown("""
        <div class='glass-card' style='background: rgba(255, 107, 53, 0.05); border: 1px solid rgba(255, 107, 53, 0.2);'>
            <h3 style='color: #ff6b35; margin-bottom: 1rem;'>📊 Your Progress</h3>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Drills Completed", f"{completed_drills}/{total_drills}")
    with col2:
        st.metric("Completion Rate", f"{progress:.0f}%")
    with col3:
        st.metric("Remaining", f"{total_drills - completed_drills}")
    
    st.progress(progress / 100)
    
    if completed_drills >= total_drills:
        st.markdown("""
            <div style='text-align: center; padding: 2rem; background: rgba(0, 255, 127, 0.1); border-radius: 15px; border: 2px solid rgba(0, 255, 127, 0.3); margin-top: 2rem;'>
                <h2 style='color: #00ff7f; margin-bottom: 1rem;'>🎉 Congratulations!</h2>
                <p style='color: #a0a0a0; font-size: 1.2rem;'>
                    You've completed all practice drills! Ready to ace your next interview?
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<div style='margin: 3rem 0;'></div>", unsafe_allow_html=True)
    
    # Navigation buttons
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        col_a, col_b = st.columns(2)
        with col_a:
            if st.button("🔙 Back to Feedback", use_container_width=True):
                st.session_state.page = 'feedback'
                st.rerun()
        with col_b:
            if st.button("🔄 Practice Again", use_container_width=True, type="primary"):
                st.session_state.page = 'practice'
                st.session_state.interview_complete = False
                st.session_state.feedback_data = {}
                st.rerun()
    
    st.markdown("<div style='margin: 2rem 0;'></div>", unsafe_allow_html=True)
    
    # Additional resources section
    st.markdown("""
        <div class='glass-card' style='background: rgba(26, 26, 26, 0.6);'>
            <h3 style='color: #ff6b35; margin-bottom: 1rem;'>📚 Additional Resources</h3>
            <div style='display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1rem;'>
                <div style='padding: 1rem; background: rgba(0, 0, 0, 0.3); border-radius: 10px;'>
                    <h4 style='color: #fff; font-size: 1rem;'>📖 Interview Preparation Guide</h4>
                    <p style='color: #a0a0a0; font-size: 0.9rem; margin: 0.5rem 0;'>Comprehensive guide to interview success</p>
                    <a href='#' style='color: #ff6b35; text-decoration: none; font-size: 0.9rem;'>Learn More →</a>
                </div>
                <div style='padding: 1rem; background: rgba(0, 0, 0, 0.3); border-radius: 10px;'>
                    <h4 style='color: #fff; font-size: 1rem;'>🎥 Video Tutorials</h4>
                    <p style='color: #a0a0a0; font-size: 0.9rem; margin: 0.5rem 0;'>Watch expert demonstrations</p>
                    <a href='#' style='color: #ff6b35; text-decoration: none; font-size: 0.9rem;'>Watch Now →</a>
                </div>
                <div style='padding: 1rem; background: rgba(0, 0, 0, 0.3); border-radius: 10px;'>
                    <h4 style='color: #fff; font-size: 1rem;'>💬 Community Forum</h4>
                    <p style='color: #a0a0a0; font-size: 0.9rem; margin: 0.5rem 0;'>Connect with other learners</p>
                    <a href='#' style='color: #ff6b35; text-decoration: none; font-size: 0.9rem;'>Join Forum →</a>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

"""Feedback page displaying interview analysis"""
import streamlit as st
from pages.navbar import show_navbar

def show():
    # Check if feedback data exists
    if not st.session_state.feedback_data:
        st.warning("No feedback available. Please complete an interview first.")
        if st.button("⬅️ Back to Practice"):
            st.session_state.page = 'practice'
            st.rerun()
        return
    
    feedback = st.session_state.feedback_data
    
    # Header
    st.markdown("""
        <div style='text-align: center; padding: 2rem 0 1rem 0;'>
            <h1>📊 Your Interview Analysis</h1>
            <p style='font-size: 1.2rem; color: #a0a0a0;'>
                Detailed multimodal feedback on your performance
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Overall score section
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown(f"""
            <div class='glass-card' style='text-align: center; background: rgba(255, 107, 53, 0.05); border: 2px solid rgba(255, 107, 53, 0.3);'>
                <h2 style='color: #a0a0a0; font-size: 1.2rem; margin-bottom: 0.5rem;'>Overall Performance</h2>
                <div style='font-size: 5rem; font-weight: 700; background: linear-gradient(135deg, #ffffff 0%, #ff6b35 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin: 1rem 0;'>
                    {feedback['overall_score']}
                </div>
                <p style='color: #a0a0a0; font-size: 1.1rem;'>out of 100</p>
                <p style='color: #a0a0a0; margin-top: 1rem;'>Interview Duration: <strong style='color: #ff6b35;'>{feedback['duration']}</strong></p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<div style='margin: 2rem 0;'></div>", unsafe_allow_html=True)
    
    # Category scores
    st.markdown("<h2 style='color: #ff6b35; margin-bottom: 1rem;'>📈 Category Breakdown</h2>", unsafe_allow_html=True)
    
    cols = st.columns(len(feedback['categories']))
    for idx, (category, data) in enumerate(feedback['categories'].items()):
        with cols[idx]:
            # Determine color based on score
            if data['score'] >= 80:
                color = "#00ff7f"
            elif data['score'] >= 60:
                color = "#f7931e"
            else:
                color = "#ff453a"
            
            st.markdown(f"""
                <div class='glass-card' style='text-align: center; min-height: 200px;'>
                    <h4 style='color: #fff; margin-bottom: 1rem; font-size: 1.1rem;'>{category}</h4>
                    <div style='font-size: 3rem; font-weight: 700; color: {color}; margin: 1rem 0;'>
                        {data['score']}
                    </div>
                    <div style='background: rgba(26, 26, 26, 0.8); border-radius: 10px; padding: 1rem; margin-top: 1rem;'>
                        <p style='color: #a0a0a0; font-size: 0.9rem; margin: 0;'>{data['feedback']}</p>
                    </div>
                </div>
            """, unsafe_allow_html=True)
    
    st.markdown("<div style='margin: 3rem 0 2rem 0;'></div>", unsafe_allow_html=True)
    
    # Timestamped analysis
    st.markdown("<h2 style='color: #ff6b35; margin-bottom: 1rem;'>⏱️ Timestamped Analysis</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color: #a0a0a0; margin-bottom: 2rem;'>Precise moments where improvements can be made</p>", unsafe_allow_html=True)
    
    for item in feedback['timestamped_analysis']:
        # Severity color coding
        severity_colors = {
            'high': '#ff453a',
            'medium': '#f7931e',
            'low': '#ffd60a'
        }
        severity_color = severity_colors.get(item['severity'], '#f7931e')
        
        st.markdown(f"""
            <div class='glass-card timeline-item' style='margin-bottom: 1.5rem;'>
                <div style='display: flex; align-items: flex-start; gap: 1rem;'>
                    <div style='background: {severity_color}; color: #000; padding: 0.5rem 1rem; border-radius: 8px; font-weight: 700; font-size: 1.1rem; min-width: 80px; text-align: center;'>
                        {item['timestamp']}
                    </div>
                    <div style='flex: 1;'>
                        <div style='display: flex; align-items: center; gap: 0.5rem; margin-bottom: 0.5rem;'>
                            <span class='badge' style='background: {severity_color}; color: #000;'>{item['severity'].upper()}</span>
                        </div>
                        <h4 style='color: #fff; margin: 0.5rem 0;'>📊 Diagnosis</h4>
                        <p style='color: #a0a0a0; margin: 0.5rem 0 1rem 0;'>{item['issue']}</p>
                        <h4 style='color: #ff6b35; margin: 0.5rem 0;'>💊 Prescription</h4>
                        <p style='color: #a0a0a0; margin: 0;'>{item['prescription']}</p>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<div style='margin: 3rem 0 2rem 0;'></div>", unsafe_allow_html=True)
    
    # Strengths and improvements section
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        st.markdown("""
            <div class='glass-card' style='background: rgba(0, 255, 127, 0.05); border: 1px solid rgba(0, 255, 127, 0.2);'>
                <h3 style='color: #00ff7f; margin-bottom: 1rem;'>✅ Strengths</h3>
            </div>
        """, unsafe_allow_html=True)
        
        for strength in feedback['strengths']:
            st.markdown(f"""
                <div style='padding: 0.75rem; margin-bottom: 0.5rem; background: rgba(26, 26, 26, 0.8); border-radius: 8px; border-left: 3px solid #00ff7f;'>
                    <p style='color: #a0a0a0; margin: 0;'>• {strength}</p>
                </div>
            """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class='glass-card' style='background: rgba(255, 107, 53, 0.05); border: 1px solid rgba(255, 107, 53, 0.2);'>
                <h3 style='color: #ff6b35; margin-bottom: 1rem;'>🎯 Key Improvements</h3>
            </div>
        """, unsafe_allow_html=True)
        
        for improvement in feedback['key_improvements']:
            st.markdown(f"""
                <div style='padding: 0.75rem; margin-bottom: 0.5rem; background: rgba(26, 26, 26, 0.8); border-radius: 8px; border-left: 3px solid #ff6b35;'>
                    <p style='color: #a0a0a0; margin: 0;'>• {improvement}</p>
                </div>
            """, unsafe_allow_html=True)
    
    st.markdown("<div style='margin: 3rem 0;'></div>", unsafe_allow_html=True)
    
    # Action buttons
    st.markdown("""
        <div style='text-align: center; padding: 2rem; background: rgba(255, 107, 53, 0.1); border-radius: 20px; border: 1px solid rgba(255, 107, 53, 0.2);'>
            <h3 style='color: #fff; margin-bottom: 1rem;'>Ready to Improve?</h3>
            <p style='color: #a0a0a0; font-size: 1.1rem;'>
                Check out our personalized practice drills to target your specific areas for improvement
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<div style='margin: 2rem 0;'></div>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        col_a, col_b = st.columns(2)
        with col_a:
            if st.button("🏋️ View Recommended Drills", use_container_width=True, type="primary"):
                st.session_state.page = 'drills'
                st.rerun()
        with col_b:
            if st.button("🔄 Retake Interview", use_container_width=True):
                st.session_state.page = 'practice'
                st.session_state.interview_complete = False
                st.session_state.feedback_data = {}
                st.rerun()
    
    st.markdown("<div style='margin: 2rem 0;'></div>", unsafe_allow_html=True)
    
    # Export feedback option
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("📥 Export Feedback as PDF", use_container_width=True):
            st.success("✅ Feedback exported successfully! (Mock functionality)")

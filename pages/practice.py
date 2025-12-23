"""Practice page for interview simulation"""
import streamlit as st
import random
from utils.mock_data import get_interview_questions, get_job_roles
from pages.navbar import show_navbar

def show():
    # Page header
    st.markdown("""
        <div style='text-align: center; padding: 2rem 0 1rem 0;'>
            <h1>🎯 Interview Practice Session</h1>
            <p style='font-size: 1.2rem; color: #a0a0a0;'>
                Upload your resume, select your target role, and start practicing
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Two-column layout for inputs
    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        st.markdown("""
            <div class='glass-card'>
                <h3 style='color: #ff6b35; margin-bottom: 1rem;'>
                    📄 Upload Your Resume
                </h3>
            </div>
        """, unsafe_allow_html=True)
        
        uploaded_file = st.file_uploader(
            "Drop your resume here or click to upload",
            type=['pdf', 'docx', 'txt'],
            help="Supported formats: PDF, DOCX, TXT"
        )
        
        if uploaded_file is not None:
            st.session_state.resume_uploaded = True
            st.session_state.resume_text = f"Uploaded: {uploaded_file.name}"
            st.success(f"✅ Resume uploaded successfully: {uploaded_file.name}")
            
            # Mock resume parsing
            st.info("""
                **Detected Skills:** Python, JavaScript, React, Node.js, Machine Learning, SQL
                
                **Experience:** 2 years
                
                **Key Projects:** E-commerce Platform, ML Recommendation System
            """)
    
    with col2:
        st.markdown("""
            <div class='glass-card'>
                <h3 style='color: #ff6b35; margin-bottom: 1rem;'>
                    🎯 Select Target Role
                </h3>
            </div>
        """, unsafe_allow_html=True)
        
        job_roles = get_job_roles()
        selected_role = st.selectbox(
            "Choose the role you're interviewing for",
            options=[""] + job_roles,
            format_func=lambda x: "Select a role..." if x == "" else x,
            help="This helps generate relevant technical questions"
        )
        
        if selected_role and selected_role != "":
            st.session_state.target_role = selected_role
            st.success(f"✅ Target role set: {selected_role}")
            
            # Show sample question preview
            questions = get_interview_questions(selected_role)
            if questions:
                st.info(f"""
                    **Sample Question Preview:**
                    
                    {questions[0]}
                """)
    
    st.markdown("---")
    
    # Interview simulation section
    if st.session_state.resume_uploaded and st.session_state.target_role:
        st.markdown("""
            <div style='text-align: center; margin: 2rem 0;'>
                <h2 style='color: #ff6b35;'>🎥 Interview Simulation</h2>
                <p style='color: #a0a0a0;'>Your webcam will be used to analyze your body language and delivery</p>
            </div>
        """, unsafe_allow_html=True)
        
        # Webcam and interview controls
        webcam_col, controls_col = st.columns([2, 1], gap="large")
        
        with webcam_col:
            st.markdown("""
                <div class='glass-card'>
                    <div style='background: #1a1a1a; border-radius: 15px; padding: 2rem; text-align: center; min-height: 400px; display: flex; align-items: center; justify-content: center; border: 2px dashed #2a2a2a;'>
                        <div>
                            <div style='font-size: 5rem; margin-bottom: 1rem;'>📹</div>
                            <h3 style='color: #ff6b35;'>Webcam Preview</h3>
                            <p style='color: #a0a0a0;'>Click "Start Interview" to begin recording</p>
                            <small style='color: #666;'>Camera access will be requested when you start</small>
                        </div>
                    </div>
                </div>
            """, unsafe_allow_html=True)
        
        with controls_col:
            st.markdown("""
                <div class='glass-card'>
                    <h3 style='color: #fff; margin-bottom: 1.5rem;'>Interview Controls</h3>
                </div>
            """, unsafe_allow_html=True)
            
            if not st.session_state.interview_started:
                if st.button("▶️ Start Interview", use_container_width=True, type="primary"):
                    st.session_state.interview_started = True
                    st.session_state.interview_complete = False
                    # Generate question based on role
                    questions = get_interview_questions(st.session_state.target_role)
                    st.session_state.current_question = random.choice(questions)
                    st.session_state.interview_duration = 0
                    st.rerun()
            else:
                # Recording status
                st.markdown("""
                    <div style='background: rgba(255, 107, 53, 0.1); padding: 1rem; border-radius: 10px; border: 1px solid #ff6b35; margin-bottom: 1rem;'>
                        <div style='display: flex; align-items: center; gap: 0.5rem;'>
                            <div style='width: 12px; height: 12px; background: #ff6b35; border-radius: 50%; animation: pulse 1.5s ease-in-out infinite;'></div>
                            <span style='color: #ff6b35; font-weight: 600;'>RECORDING</span>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
                
                # Timer
                st.metric("Duration", f"{st.session_state.interview_duration // 60}:{st.session_state.interview_duration % 60:02d}")
                
                # Control buttons
                col_a, col_b = st.columns(2)
                with col_a:
                    if st.button("⏸️ Pause", use_container_width=True):
                        st.info("Interview paused")
                
                with col_b:
                    if st.button("⏹️ Stop", use_container_width=True):
                        st.session_state.interview_complete = True
                        st.session_state.interview_started = False
                        # Generate mock feedback
                        from utils.mock_data import get_mock_feedback
                        st.session_state.feedback_data = get_mock_feedback()
                        st.session_state.page = 'feedback'
                        st.rerun()
                
                st.markdown("<div style='margin: 1.5rem 0;'></div>", unsafe_allow_html=True)
                
                # Tips section
                st.markdown("""
                    <div style='background: rgba(26, 26, 26, 0.8); padding: 1rem; border-radius: 10px; border: 1px solid #2a2a2a;'>
                        <p style='color: #a0a0a0; font-size: 0.9rem; margin: 0;'>
                            <strong style='color: #ff6b35;'>💡 Tips:</strong><br>
                            • Maintain eye contact with camera<br>
                            • Sit up straight<br>
                            • Speak clearly and confidently<br>
                            • Avoid filler words
                        </p>
                    </div>
                """, unsafe_allow_html=True)
        
        # Current question display
        if st.session_state.interview_started and st.session_state.current_question:
            st.markdown("<div style='margin: 2rem 0;'></div>", unsafe_allow_html=True)
            st.markdown(f"""
                <div class='glass-card' style='background: rgba(255, 107, 53, 0.05); border: 2px solid rgba(255, 107, 53, 0.3);'>
                    <h3 style='color: #ff6b35; margin-bottom: 1rem;'>
                        ❓ Current Question
                    </h3>
                    <p style='font-size: 1.3rem; color: #fff; line-height: 1.6;'>
                        {st.session_state.current_question}
                    </p>
                    <div style='margin-top: 1.5rem; padding: 1rem; background: rgba(0, 0, 0, 0.3); border-radius: 10px;'>
                        <p style='color: #a0a0a0; margin: 0; font-size: 0.95rem;'>
                            <strong>💡 Tip:</strong> Take a moment to structure your answer using the STAR method 
                            (Situation, Task, Action, Result)
                        </p>
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
            # Next question button (for demo)
            col1, col2, col3 = st.columns([1, 1, 1])
            with col2:
                if st.button("⏭️ Next Question", use_container_width=True):
                    questions = get_interview_questions(st.session_state.target_role)
                    st.session_state.current_question = random.choice(questions)
                    st.rerun()
    
    else:
        # Show prompts if not ready
        st.markdown("""
            <div style='text-align: center; padding: 4rem 2rem; background: rgba(26, 26, 26, 0.6); border-radius: 20px; border: 2px dashed #2a2a2a;'>
                <div style='font-size: 4rem; margin-bottom: 1rem;'>⬆️</div>
                <h3 style='color: #ff6b35;'>Ready to Begin?</h3>
                <p style='color: #a0a0a0; font-size: 1.1rem;'>
                    Please upload your resume and select your target role to start the interview simulation
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    # Back to home button
    st.markdown("<div style='margin: 3rem 0 1rem 0;'></div>", unsafe_allow_html=True)
    if st.button("⬅️ Back to Home"):
        st.session_state.page = 'landing'
        st.rerun()

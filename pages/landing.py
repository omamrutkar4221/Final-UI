"""Landing page for CharismaAI"""
import streamlit as st
from pages.navbar import show_navbar

def show():
    # Hero section
    st.markdown("""
        <div style='text-align: center; padding: 4rem 0 2rem 0;' class='fade-in'>
            <h1 style='font-size: 4rem; margin-bottom: 1rem;'>
                CharismaAI
            </h1>
            <p style='font-size: 1.5rem; color: #a0a0a0; max-width: 800px; margin: 0 auto 2rem auto;'>
                Master Interview Confidence with AI-Powered Multimodal Coaching
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    # Features section
    st.markdown("---")
    st.markdown("<h2 style='text-align: center; margin: 3rem 0 2rem 0;'>Why CharismaAI Stands Out</h2>", unsafe_allow_html=True)
    
    feat1, feat2, feat3 = st.columns(3, gap="large")
    
    with feat1:
        st.markdown("""
            <div class='glass-card' style='text-align: center;'>
                <div style='font-size: 3rem; margin-bottom: 1rem;'>👁️🎙️</div>
                <h3 style='color: #ff6b35;'>True Multimodality</h3>
                <p>
                    Leverages Gemini's unique ability to "see" and "hear" simultaneously, 
                    capturing the 90% of communication that text-only models miss
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with feat2:
        st.markdown("""
            <div class='glass-card' style='text-align: center;'>
                <div style='font-size: 3rem; margin-bottom: 1rem;'>🔐</div>
                <h3 style='color: #ff6b35;'>Privacy-First</h3>
                <p>
                    RAM-only processing with no database required. Your interview data 
                    is never stored, ensuring complete privacy
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with feat3:
        st.markdown("""
            <div class='glass-card' style='text-align: center;'>
                <div style='font-size: 3rem; margin-bottom: 1rem;'>⚡</div>
                <h3 style='color: #ff6b35;'>Enterprise-Grade</h3>
                <p>
                    Agentic orchestration with Google ADK demonstrates a sophisticated 
                    "System," not just a simple API wrapper
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    # CTA section
    st.markdown("<div style='height: 3rem;'></div>", unsafe_allow_html=True)
    
    st.markdown("""
        <div style='text-align: center; padding: 3rem; background: linear-gradient(135deg, rgba(255, 107, 53, 0.1) 0%, rgba(247, 147, 30, 0.1) 100%); border-radius: 20px; border: 1px solid rgba(255, 107, 53, 0.2);'>
            <h2 style='color: #fff; margin-bottom: 1rem; font-size: 2.5rem;'>
                Ready to Transform Your Interview Performance?
            </h2>
            <p style='font-size: 1.2rem; color: #a0a0a0; margin-bottom: 2rem;'>
                Get instant, actionable feedback on your delivery in seconds
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 Start Free Practice", use_container_width=True, type="primary"):
            st.session_state.page = 'practice'
            st.rerun()
    
    # Footer
    st.markdown("<div style='height: 2rem;'></div>", unsafe_allow_html=True)
    st.markdown("""
        <div style='text-align: center; padding: 2rem; color: #666;'>
            <p>Built with Google Gemini 1.5 Pro & ADK • Privacy-First Architecture • Enterprise-Grade AI</p>
        </div>
    """, unsafe_allow_html=True)

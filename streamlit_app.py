import streamlit as st
import pickle
import re

# Page configuration
st.set_page_config(
    page_title="Phishing Website Detection",
    page_icon="🔒",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1e3a8a;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        text-align: center;
        color: #6b7280;
        margin-bottom: 2rem;
    }
    .result-box {
        padding: 2rem;
        border-radius: 10px;
        margin: 2rem 0;
        text-align: center;
        font-size: 1.5rem;
        font-weight: bold;
    }
    .safe {
        background-color: #d1fae5;
        color: #065f46;
        border: 2px solid #10b981;
    }
    .danger {
        background-color: #fee2e2;
        color: #991b1b;
        border: 2px solid #ef4444;
    }
    .error {
        background-color: #fef3c7;
        color: #92400e;
        border: 2px solid #f59e0b;
    }
    .stButton>button {
        width: 100%;
        background-color: #6366f1;
        color: white;
        font-size: 1.1rem;
        padding: 0.75rem 2rem;
        border-radius: 8px;
        border: none;
        font-weight: 600;
    }
    .stButton>button:hover {
        background-color: #4f46e5;
    }
</style>
""", unsafe_allow_html=True)

# Load the model and vectorizer
@st.cache_resource
def load_model():
    try:
        vector = pickle.load(open("vectorizer.pkl", 'rb'))
        model = pickle.load(open("phishing.pkl", 'rb'))
        return vector, model
    except FileNotFoundError:
        st.error("⚠️ Model files not found! Please ensure 'vectorizer.pkl' and 'phishing.pkl' are in the same directory.")
        st.stop()

vector, model = load_model()

# Header section
st.markdown('<div class="main-header">🔒 Phishing Website Detection</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Protect yourself from malicious websites. Enter a URL below to check if it\'s safe or a potential phishing site.</div>', unsafe_allow_html=True)

# Create columns for better layout
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    # URL input form
    with st.form(key='url_form'):
        url = st.text_input(
            "🌐 Enter Website URL",
            placeholder="https://example.com",
            help="Enter the full URL of the website you want to check"
        )
        
        submit_button = st.form_submit_button(label='🔍 Check Website')
    
    # Process the URL when submitted
    if submit_button:
        if url:
            # Clean the URL
            cleaned_url = re.sub(r'^https?://(www\.)?', '', url)
            
            # Show processing message
            with st.spinner('Analyzing URL...'):
                # Make prediction
                predict = model.predict(vector.transform([cleaned_url]))[0]
            
            # Display result
            if predict == 'bad':
                st.markdown(
                    '<div class="result-box danger">⚠️ Warning: This is a Phishing Website!</div>',
                    unsafe_allow_html=True
                )
                st.error("🚨 This website appears to be malicious. Do NOT enter any personal information!")
                
            elif predict == 'good':
                st.markdown(
                    '<div class="result-box safe">✅ This is a Safe and Healthy Website!</div>',
                    unsafe_allow_html=True
                )
                st.success("✨ This website appears to be legitimate and safe to visit.")
                
            else:
                st.markdown(
                    '<div class="result-box error">❓ Something went wrong!</div>',
                    unsafe_allow_html=True
                )
                st.warning("Please try again or contact support if the issue persists.")
        else:
            st.warning("⚠️ Please enter a URL to check.")

# Add information section
st.markdown("---")

# Create three columns for information
info_col1, info_col2, info_col3 = st.columns(3)

with info_col1:
    st.markdown("### 🎯 About")
    st.write("This tool uses machine learning to detect phishing websites by analyzing URL patterns and characteristics.")

with info_col2:
    st.markdown("### 🔐 How it Works")
    st.write("Our model examines various URL features to identify suspicious patterns commonly used in phishing attacks.")

with info_col3:
    st.markdown("### ⚡ Features")
    st.write("Real-time detection, high accuracy, and easy-to-use interface to keep you safe online.")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #6b7280; padding: 2rem;'>"
    "Stay safe online! Always verify URLs before entering sensitive information."
    "</div>",
    unsafe_allow_html=True
)

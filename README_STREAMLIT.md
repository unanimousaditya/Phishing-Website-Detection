# Phishing Website Detection System - Streamlit Version

A modern, user-friendly web application built with Streamlit to detect phishing websites using machine learning.

## 🚀 Features

- **Real-time Detection**: Instantly check if a URL is safe or potentially malicious
- **Clean UI**: Modern, responsive interface with beautiful styling
- **Easy to Use**: Simple URL input with clear results
- **Fast Processing**: Quick predictions using pre-trained ML model

## 📋 Prerequisites

- Python 3.8 or higher
- Model files: `vectorizer.pkl` and `phishing.pkl`

## 🔧 Installation

1. Install the required packages:

```bash
pip install -r requirements.txt
```

## 🏃 Running the Application

Run the Streamlit app with:

```bash
streamlit run streamlit_app.py
```

The application will open in your default web browser at `http://localhost:8501`

## 📱 How to Use

1. Enter a website URL in the input field
2. Click the "Check Website" button
3. View the result:
   - ✅ **Green**: Safe website
   - ⚠️ **Red**: Phishing website (dangerous)
   - ❓ **Yellow**: Error occurred

## 🎨 Features of Streamlit Version

- Modern, responsive design
- Color-coded results for easy understanding
- Real-time processing with loading indicators
- Informative sections about how the tool works
- Mobile-friendly interface

## 📊 Model Information

The application uses:

- Pre-trained ML model (`phishing.pkl`)
- TF-IDF Vectorizer (`vectorizer.pkl`)

## ⚙️ Configuration

You can customize the app by modifying:

- Page title and icon in `st.set_page_config()`
- Custom CSS in the `st.markdown()` sections
- Layout columns and spacing

## 🚀 Deployment Options

### Streamlit Cloud (Recommended)

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Deploy directly from your repository

### Other Options

- Docker
- Heroku
- AWS/GCP/Azure

## 🛠️ Differences from Flask Version

- **No HTML templates needed**: Everything is in Python
- **Built-in UI components**: No CSS/HTML knowledge required
- **Automatic reload**: Changes reflect immediately during development
- **Easier deployment**: One-click deploy on Streamlit Cloud

## 📝 Notes

- Ensure model files are in the same directory as `streamlit_app.py`
- The app will cache the model for better performance
- Check Streamlit documentation for advanced features

## 🤝 Support

For issues or questions, refer to the [Streamlit documentation](https://docs.streamlit.io)

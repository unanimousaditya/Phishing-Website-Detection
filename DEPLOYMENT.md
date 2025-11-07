# 🚀 Deploy to Streamlit Cloud

## Quick Deployment Steps

### 1. Your GitHub Repository

✅ **Already Done!** Your code is now at:
`https://github.com/unanimousaditya/Phishing-Website-Detection`

### 2. Deploy on Streamlit Cloud

1. **Go to Streamlit Cloud**

   - Visit: https://share.streamlit.io/

2. **Sign in with GitHub**

   - Click "Sign in with GitHub"
   - Authorize Streamlit Cloud

3. **Create New App**

   - Click "New app" button
   - Select your repository: `unanimousaditya/Phishing-Website-Detection`
   - Branch: `main`
   - Main file path: `streamlit_app.py`
   - Click "Deploy!"

4. **Wait for Deployment**
   - Streamlit Cloud will install dependencies from `requirements.txt`
   - Your app will be live in 2-3 minutes

### 3. Your App URL

Once deployed, you'll get a URL like:
`https://unanimousaditya-phishing-website-detection-streamlit-app-xxxxx.streamlit.app`

## 📝 Important Notes

- ✅ `streamlit_app.py` is your main file
- ✅ `requirements.txt` has all dependencies
- ✅ Model files (`phishing.pkl`, `vectorizer.pkl`) are included
- ✅ App will automatically reload on new commits

## 🔧 Troubleshooting

### If deployment fails:

1. **Check Requirements**

   - Ensure `requirements.txt` has correct package versions
   - Current: `streamlit==1.29.0`

2. **Model Files**

   - Verify `phishing.pkl` and `vectorizer.pkl` are in repo
   - Check file sizes (should be uploaded to GitHub)

3. **Python Version**
   - Streamlit Cloud uses Python 3.9+ by default
   - Add `.streamlit/config.toml` if you need specific settings

## 🎨 Customization

After deployment, you can:

- Update code → Push to GitHub → Auto-redeploys
- Add secrets in Streamlit Cloud settings
- Configure custom domain
- Monitor app analytics

## 📱 Share Your App

Once live, share your URL with anyone!
No server management needed - Streamlit handles everything! 🎉

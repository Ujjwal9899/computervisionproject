# NeuroHire AI - Quick Start Guide

## 🚀 How to Run This Project

### Option 1: Simple Frontend Only (No ML Backend)

**Just open the HTML file directly:**

1. **Double-click `index.html`** in your file explorer
   - OR right-click → Open with → Your browser (Chrome, Firefox, Edge)
   - The website will work with simulated data

2. **Allow camera access** when prompted

3. **Click "Start Analysis"** to begin

✅ **This works immediately without any installation!**

---

### Option 2: Full System with Python Backend

#### Step 1: Install Python

**Check if Python is installed:**
```cmd
python --version
```

If not installed, download from: https://www.python.org/downloads/
- Choose Python 3.8 or higher
- ✅ Check "Add Python to PATH" during installation

#### Step 2: Install Dependencies

Open Command Prompt in this folder and run:

```cmd
pip install tensorflow opencv-python numpy flask flask-cors pillow scikit-learn pandas matplotlib seaborn
```

Or use the requirements file:
```cmd
pip install -r requirements.txt
```

#### Step 3: Start the Server

```cmd
python api_server.py
```

You should see:
```
============================================================
NeuroHire AI - API Server
============================================================
Server starting on http://localhost:5000
```

#### Step 4: Open in Browser

Navigate to: **http://localhost:5000**

---

## 🎯 Quick Test

### Test the Frontend
1. Open `index.html` in browser
2. Click "Start Analysis"
3. Allow camera access
4. See real-time emotion detection

### Test the API (if running backend)
Open a new Command Prompt:
```cmd
curl http://localhost:5000/api/health
```

Should return:
```json
{
  "status": "healthy",
  "service": "NeuroHire AI",
  "version": "1.0.0"
}
```

---

## 🐛 Troubleshooting

### Camera Not Working?
- Check browser permissions (click lock icon in address bar)
- Try a different browser (Chrome recommended)
- Make sure no other app is using the camera

### Python Not Found?
```cmd
# Try python3 instead
python3 --version

# Or use py launcher (Windows)
py --version
```

### Port 5000 Already in Use?
Edit `api_server.py` line 123:
```python
app.run(debug=True, host='0.0.0.0', port=8080)  # Change to 8080
```

### Module Not Found Error?
```cmd
# Upgrade pip first
python -m pip install --upgrade pip

# Then install again
pip install -r requirements.txt
```

---

## 📱 What You'll See

1. **Hero Section** - Landing page with gradient animations
2. **Analysis Section** - Live webcam with emotion detection
3. **Career Section** - Top career recommendations
4. **Dashboard** - Personality insights and interview coach

---

## ⚡ Performance Tips

- **Use Chrome or Edge** for best performance
- **Good lighting** improves emotion detection
- **Face the camera directly** for accurate results
- **Wait 30 seconds** before generating report

---

## 🎨 Features You Can Try

✅ Theme toggle (moon/sun icon)
✅ Start/stop camera
✅ View real-time emotions
✅ See personality radar chart
✅ Get career matches
✅ Generate interview questions

---

## 💡 Need Help?

- Check the full README.md for detailed documentation
- Make sure your webcam is connected and working
- Try refreshing the page if something doesn't load

**Enjoy using NeuroHire AI! 🧠✨**

# 🚀 Getting Started Guide

## Quick Start (3 Steps)

### **Step 1: Install Python**
If you don't have Python installed:
1. Go to https://www.python.org/downloads/
2. Download Python 3.9 or higher
3. Run the installer (✅ check "Add Python to PATH")

---

### **Step 2: Install Dependencies**

#### **Option A: Automatic (Windows)**
1. Double-click `run.bat`
2. Wait for setup to complete
3. Your app will launch automatically

#### **Option B: Automatic (Mac/Linux)**
```bash
chmod +x run.sh
./run.sh
```

#### **Option C: Manual**
```bash
pip install -r requirements.txt
```

---

### **Step 3: Run the App**

#### **Option A: Use the Script**
- **Windows:** Double-click `run.bat`
- **Mac/Linux:** Run `./run.sh`

#### **Option B: Manual**
```bash
streamlit run app.py
```

---

## 🎯 What Happens Next?

1. A browser window will open at `http://localhost:8501`
2. You'll see the Happiness Prediction App
3. Navigate using the sidebar menu

---

## 📝 How to Use the App

### **Home Page (🏠)**
- Overview of the project
- Key statistics about the data
- Model accuracy info

### **Predict Happiness (🔮)**
1. Fill in your lifestyle details
2. Click "Predict Happiness"
3. Get your personalized prediction
4. Receive smart recommendations

### **Data Insights (📊)**
- Explore happiness trends
- View correlations
- Compare demographics

### **About (ℹ️)**
- Learn about the project
- Research methodology
- Future plans

---

## 🔧 Troubleshooting

### **"Python not found"**
- Install Python from https://www.python.org
- Make sure to add Python to PATH during installation

### **"ModuleNotFoundError: No module named 'streamlit'"**
```bash
pip install -r requirements.txt
```

### **"project data.csv not found"**
- Make sure `project data.csv` is in the same folder as `app.py`
- The file should be in: `C:\Users\avisw\Desktop\Git project\What makes you happy\`

### **Port 8501 already in use**
```bash
streamlit run app.py --server.port 8502
```

### **App runs but shows blank page**
- Try refreshing the browser (F5 or Ctrl+R)
- Clear browser cache and cookies
- Close and restart the app

---

## 📊 System Requirements

- **OS:** Windows, Mac, or Linux
- **Python:** 3.8 or higher
- **RAM:** 2 GB minimum
- **Disk Space:** 500 MB

---

## 🌐 Accessing the App

Once running, you can access the app at:
- **Local:** `http://localhost:8501`
- **Network:** Check terminal for your IP address

---

## 💡 Tips

1. **Keep terminal open** – The terminal window must stay open while using the app
2. **Ctrl+C to stop** – Press Ctrl+C in terminal to stop the app
3. **Auto-reload** – Changes to `app.py` auto-reload (refresh browser)
4. **Cache** – First run may take longer as models are trained

---

## 📞 Need Help?

If you encounter any issues:
1. Check the **Troubleshooting** section above
2. Ensure all files are in the correct folder
3. Verify Python version: `python --version`
4. Check internet connection (for downloading packages)

---

## ✨ Enjoy!

You're all set! Start the app and explore what makes you happy! 😊

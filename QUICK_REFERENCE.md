# ⚡ Quick Reference Card

## 🚀 Running the App

### **Windows Users**
```
Double-click: run.bat
```

### **Mac/Linux Users**
```bash
bash run.sh
```

### **Manual (All Platforms)**
```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## 📍 Navigation Shortcuts

| Page | Shortcut | What It Does |
|------|----------|-------------|
| 🏠 Home | Sidebar > Home | Project overview |
| 🔮 Predict | Sidebar > Predict Happiness | Get predictions |
| 📊 Data | Sidebar > Data Insights | View analytics |
| ℹ️ About | Sidebar > About | Project info |

---

## 🎯 Quick Prediction Steps

1. Click **🔮 Predict Happiness** in sidebar
2. Fill in the form (takes ~2 mins)
3. Click **🎯 Predict Happiness** button
4. See your personalized prediction
5. Get actionable recommendations

---

## 📊 Input Fields Explained

| Field | What It Means | Range |
|-------|--------------|-------|
| **Age** | Your age in years | 18-70 |
| **Gender** | Your gender | Male/Female/Other |
| **Annual Income** | Your yearly income | 4 levels |
| **Residence** | Where you live | Urban/Suburbs/Rural |
| **Study/Work Time** | Hours spent daily | 0-12 hrs |
| **Family Time** | Hours with family | 0-12 hrs |
| **Friends Time** | Hours with friends | 0-12 hrs |
| **Hobbies Time** | Hours on hobbies | 0-12 hrs |
| **Health Impact** | How health affects mood | 1-5 scale |

---

## 🎯 Understanding Your Results

### **Prediction Output**
- 😊 = You're predicted to be **HAPPY**
- 😔 = You might benefit from improvements

### **Confidence Score**
- **90%+** = Model is very confident
- **70-90%** = Model is confident
- **Below 70%** = More uncertain, take with grain of salt

### **Recommendations**
Smart suggestions based on YOUR specific data:
- ✅ What you're doing well
- 💡 What could improve
- 🎯 Specific action items

---

## 🐛 Troubleshooting Quick Links

| Problem | Solution |
|---------|----------|
| App won't start | See GETTING_STARTED.md - Troubleshooting |
| Blank page | Refresh browser (Ctrl+R) |
| Data not found | Check project data.csv exists |
| Python not found | Install from python.org |
| Port in use | Run on different port: `streamlit run app.py --server.port 8502` |

---

## 📞 Files Reference

| File | Purpose |
|------|---------|
| `app.py` | Main application |
| `requirements.txt` | Dependencies |
| `run.bat` | Windows launcher |
| `run.sh` | Mac/Linux launcher |
| `project data.csv` | Survey data |
| `GETTING_STARTED.md` | Detailed setup guide |
| `README_NEW.md` | Full documentation |
| `PROJECT_STRUCTURE.md` | Technical details |

---

## 💡 Pro Tips

1. **First run is slower** – Model trains on first load (1-2 mins)
2. **Subsequent runs are instant** – Data is cached
3. **Ctrl+C to stop** – Press in terminal to stop app
4. **Keep terminal open** – App runs in terminal window
5. **Auto-refresh** – Changes to app.py auto-reload

---

## 🌐 Access URLs

- **Local:** `http://localhost:8501`
- **Network:** `http://[YOUR_IP]:8501`
- **Different Port:** `http://localhost:8502` (if 8501 busy)

---

## ✨ Features at a Glance

✅ Happiness prediction (95.76% accurate)
✅ Personalized recommendations  
✅ Data visualizations & insights  
✅ Interactive dashboard  
✅ Model explainability  
✅ Responsive design  
✅ No internet required (local)  
✅ Easy to use  

---

## 🎓 Sections Overview

### **Home Page** 🏠
- Quick stats
- Project overview
- Model accuracy

### **Predict Page** 🔮
- Input your lifestyle
- Get predictions
- Get recommendations

### **Insights Page** 📊
- Happiness trends
- Demographics analysis
- Feature correlations
- Comparative charts

### **About Page** ℹ️
- Research details
- Key findings
- Team info
- Future plans

---

## 🔄 Quick Workflow

```
1. Start App → 2. Choose "Predict" → 3. Fill Form → 4. Get Results → 5. Read Recommendations
```

---

## 📈 What the Model Tells You

**About You:**
- Current happiness level prediction
- Confidence in that prediction
- Which factors help vs. hurt

**Recommendations:**
- Increase time on what matters
- Reduce what's dragging you down
- Specific, actionable advice

---

## 🎯 Common Questions

**Q: Is my data saved?**
A: No! Your inputs are only used for prediction, not stored.

**Q: Can I use this offline?**
A: Yes! The app runs entirely locally.

**Q: How accurate is it?**
A: 95.76% on the training data. Your results may vary.

**Q: Can I share predictions?**
A: Currently local-only. Deploy to cloud for sharing.

---

**Happy exploring! 😊**

For more help, see `GETTING_STARTED.md` or `README_NEW.md`

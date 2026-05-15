# 😊 What Makes You Happy? – Interactive ML Web App

## 📌 Project Overview
This project is an **interactive web application** that predicts happiness levels based on lifestyle factors using Machine Learning. It transforms survey-based data analysis into a user-friendly interface where users can input their lifestyle details and receive personalized happiness predictions with actionable recommendations.

The app demonstrates an **complete ML workflow** combined with a production-ready web interface, including data preprocessing, exploratory data analysis, model training, and interactive predictions.

---

## 🎯 Features
✨ **Happiness Prediction** – Get personalized predictions based on your lifestyle  
📊 **Data Insights** – Explore happiness trends across demographics  
💡 **Smart Recommendations** – Receive tailored suggestions to improve happiness  
🎓 **Model Transparency** – Understand the ML model's decision-making  
🚀 **Interactive Dashboard** – Beautiful, user-friendly interface  

---

## 🧠 Technologies Used
- **Framework:** Streamlit (Web UI)
- **ML Library:** Scikit-learn (Random Forest Classifier)
- **Data Processing:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn
- **Language:** Python

---

## 📂 Project Files
```
What makes you happy/
├── app.py                          # Main Streamlit app
├── Project Final Happyyy - Copy.ipynb  # Original Jupyter notebook with analysis
├── project data.csv                # Survey data (262 responses)
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation & Running

1. **Clone/Download the project**
   ```bash
   cd "c:\Users\avisw\Desktop\Git project\What makes you happy"
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the app**
   ```bash
   streamlit run app.py
   ```

4. **Open in browser**
   - The app will automatically open at `http://localhost:8501`
   - If not, manually visit the URL shown in terminal

---

## 📊 Model Performance
- **Algorithm:** Random Forest Classifier
- **Accuracy:** 95.76%
- **Precision:** High
- **Recall:** Balanced
- **Training Data:** 262 survey responses with 14 features

---

## 📋 Features Analyzed
- Age & Demographics
- Annual Income
- Work/Study Time
- Family Time
- Partner Time
- Friends Time
- Hobbies Time
- Personal Time
- Health Impact on Happiness
- Residence Type (Urban/Rural/Suburbs)
- Student Status
- Family Living Situation

---

## 📱 App Sections

### 🏠 Home
- Project overview
- Key statistics
- Model performance metrics

### 🔮 Predict Happiness
- Interactive form to input lifestyle details
- Real-time happiness prediction
- Confidence score
- Personalized recommendations

### 📊 Data Insights
- Happiness distribution analysis
- Demographic trends
- Feature correlations
- Comparative analysis

### ℹ️ About
- Project background
- Research details
- Key findings
- Future enhancements

---

## 🎯 Workflow
1. **Data Loading & Cleaning** – Handle missing values, convert data types
2. **Exploratory Data Analysis** – Statistical analysis and visualizations  
3. **Feature Engineering** – Create meaningful features from raw data
4. **Model Training** – Train Random Forest Classifier
5. **Model Evaluation** – Validate accuracy and metrics
6. **Web Interface** – Interactive Streamlit dashboard
7. **Prediction & Recommendations** – User-facing predictions with suggestions

---

## 🔍 Key Findings
- **Family Time** is a strong predictor of happiness
- **Work-Life Balance** significantly impacts well-being
- **Social Interactions** (family, partner, friends) are crucial
- **Health** perception affects happiness levels
- **Income** has moderate correlation with happiness

---

## 📈 Future Enhancements
1. Increase dataset size for better generalization
2. Add NLP analysis for text responses
3. Implement real-time feedback loop
4. Deploy to cloud (Streamlit Cloud, Heroku, AWS)
5. Add personalized intervention recommendations
6. Create mobile app version
7. Integrate with health tracking APIs

---

## 👥 Team
- **Avisweta De** (MSD25001)
- **Moumita Paul** (MSA25014)

---

## 📝 License
This project is open source and available for educational purposes.

---

## 🤝 Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

---

## 💬 Feedback
Have suggestions or feedback? Feel free to reach out or open an issue!

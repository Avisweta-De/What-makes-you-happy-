import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import seaborn as sns

# =====================================================
# PAGE CONFIG
# =====================================================
st.set_page_config(
    page_title="What Makes You Happy?",
    page_icon="😊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# CUSTOM CSS - COLORFUL & VIBRANT
# =====================================================
st.markdown("""
    <style>
    /* Main Container */
    .main {
        padding: 2rem;
        background: linear-gradient(135deg, #ffeaa7 0%, #fab1a0 25%, #a29bfe 50%, #74b9ff 75%, #81ecec 100%);
        background-size: 400% 400%;
        animation: gradient 15s ease infinite;
    }
    
    @keyframes gradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Headers */
    h1 {
        color: #ff6b9d;
        text-align: center;
        font-size: 3.5rem;
        font-weight: 900;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 0.5rem;
        animation: bounce 2s infinite;
    }
    
    @keyframes bounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-10px); }
    }
    
    h2 {
        color: #0984e3;
        font-size: 2rem;
        margin-top: 1.5rem;
        border-bottom: 3px solid #6c5ce7;
        padding-bottom: 0.5rem;
    }
    
    h3 {
        color: #e17055;
        font-size: 1.5rem;
    }
    
    /* Metric Cards */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        box-shadow: 0 8px 16px rgba(0,0,0,0.1);
        transition: transform 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 24px rgba(0,0,0,0.15);
    }
    
    .metric-card.blue {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    .metric-card.pink {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    }
    
    .metric-card.teal {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
    }
    
    .metric-card.green {
        background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
    }
    
    /* Forms */
    .stForm {
        background: linear-gradient(135deg, rgba(255,255,255,0.95) 0%, rgba(240,248,255,0.95) 100%);
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        border: 2px solid #74b9ff;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%) !important;
        color: white !important;
        font-weight: bold !important;
        font-size: 1.1rem !important;
        padding: 0.75rem 2rem !important;
        border-radius: 25px !important;
        border: none !important;
        box-shadow: 0 4px 15px rgba(245, 87, 108, 0.4) !important;
        transition: all 0.3s ease !important;
    }
    
    .stButton > button:hover {
        transform: scale(1.05) !important;
        box-shadow: 0 6px 20px rgba(245, 87, 108, 0.6) !important;
    }
    
    /* Select Boxes */
    .stSelectbox, .stSlider {
        padding: 1rem;
        background-color: rgba(255,255,255,0.9) !important;
        border-radius: 10px;
        border: 2px solid #74b9ff !important;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background-color: rgba(255,255,255,0.5);
        padding: 0.5rem;
        border-radius: 15px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: #74b9ff;
        color: white !important;
        border-radius: 10px;
        font-weight: bold;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
    }
    
    /* Success/Warning Messages */
    .stSuccess {
        background-color: #d4edda !important;
        border-color: #43e97b !important;
        color: #155724 !important;
        border-radius: 15px !important;
    }
    
    .stWarning {
        background-color: #fff3cd !important;
        border-color: #ffc107 !important;
        color: #856404 !important;
        border-radius: 15px !important;
    }
    
    .stInfo {
        background-color: #d1ecf1 !important;
        border-color: #4facfe !important;
        color: #0c5460 !important;
        border-radius: 15px !important;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%) !important;
    }
    
    [data-testid="stSidebar"] .stRadio {
        color: white !important;
    }
    
    [data-testid="stSidebar"] .stRadio > label {
        color: white !important;
        font-weight: bold !important;
    }
    
    /* Text Styling */
    .happy-text {
        color: #ff6b9d;
        font-weight: bold;
        font-size: 1.2rem;
    }
    
    .recommendation {
        background-color: #fff9e6;
        padding: 1rem;
        border-left: 5px solid #f5d547;
        border-radius: 8px;
        margin: 0.5rem 0;
    }
    </style>
    """, unsafe_allow_html=True)

# =====================================================
# LOAD/PREPARE DATA
# =====================================================
@st.cache_resource
def load_and_prepare_data():
    """Load and preprocess the dataset"""
    df = pd.read_csv("project data.csv")
    
    # Strip extra spaces from column names
    df.columns = df.columns.str.strip()
    
    # Drop Timestamp column if it exists (first column)
    if df.columns[0].lower() == "timestamp":
        df = df.drop(columns=df.columns[0])
    
    # Rename columns
    df = df.rename(columns={
        df.columns[0]: "Age",
        df.columns[1]: "Gender",
        df.columns[2]: "Annual_Income",
        df.columns[3]: "Current_Residence",
        df.columns[4]: "Student",
        df.columns[5]: "Stay_with_family",
        df.columns[6]: "Study_time",
        df.columns[7]: "Hobbies_time",
        df.columns[8]: "Personal_needs",
        df.columns[9]: "Family_time",
        df.columns[10]: "Partner_time",
        df.columns[11]: "Friends_time",
        df.columns[12]: "Health_affect_happiness",
        df.columns[13]: "Overall_Happiness"
    })
    
    # Clean and convert data types
    import re
    obj_cols = df.select_dtypes(include="object").columns
    for col in obj_cols:
        df[col] = (
            df[col].astype(str)
            .str.strip()
            .str.replace("\n", "", regex=False)
            .str.replace("\r", "", regex=False)
        )
    
    # Time columns
    time_cols = [
        "Study_time", "Hobbies_time", "Personal_needs",
        "Family_time", "Partner_time", "Friends_time"
    ]
    
    def convert_to_midpoint(x):
        if pd.isna(x):
            return np.nan
        x = str(x).lower()
        for word in ["hours", "hour", "hrs", "hr"]:
            x = x.replace(word, "")
        x = x.strip()
        if x == "":
            return np.nan
        if "+" in x:
            try:
                return float(x.replace("+", "").strip())
            except ValueError:
                return np.nan
        if "-" in x:
            try:
                low, high = x.split("-")[0].strip(), x.split("-")[1].strip()
                return (float(low) + float(high)) / 2
            except:
                return np.nan
        try:
            return float(x)
        except:
            return np.nan
    
    # Apply conversion to time columns (compatible with pandas 1.x and 2.x)
    for col in time_cols:
        df[col] = df[col].apply(convert_to_midpoint)
    
    # Income conversion
    def convert_income(x):
        x = str(x).strip().lower()
        if "less" in x and "2" in x:
            return 1.0
        if "more" in x and "12" in x:
            return 15.0
        nums = re.findall(r"\d+", x)
        if len(nums) == 2:
            low, high = map(float, nums)
            return (low + high) / 2.0
        if len(nums) == 1:
            return float(nums[0])
        return np.nan
    
    df["Annual_Income"] = df["Annual_Income"].apply(convert_income)
    
    # Convert to numeric
    numeric_cols = [
        "Age", "Annual_Income",
        "Study_time", "Hobbies_time", "Personal_needs",
        "Family_time", "Partner_time", "Friends_time",
        "Health_affect_happiness", "Overall_Happiness"
    ]
    
    df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors="coerce")
    
    return df

@st.cache_resource
def train_model(df):
    """Train the Random Forest model"""
    target = "Overall_Happiness"
    
    # Create binary target
    df["Is_happy"] = (df["Overall_Happiness"] >= 3).astype(int)
    
    X = df.drop(columns=["Is_happy", "Overall_Happiness"])
    y = df["Is_happy"]
    
    cat_cols = X.select_dtypes(include=["object", "category"]).columns.tolist()
    num_cols = X.select_dtypes(include=["int64", "float64"]).columns.tolist()
    
    # Preprocessing
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), num_cols),
            ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
        ]
    )
    
    # Pipeline
    clf = Pipeline(steps=[
        ("preprocess", preprocessor),
        ("model", RandomForestClassifier(
            n_estimators=300,
            max_depth=15,
            random_state=42,
            class_weight="balanced"
        ))
    ])
    
    # Train
    clf.fit(X, y)
    
    return clf, X, y, num_cols, cat_cols

# =====================================================
# MAIN APP
# =====================================================
st.title("😊 What Makes You Happy?")
st.subheader("AI-Powered Happiness Prediction System")

# Load data
try:
    df = load_and_prepare_data()
    clf, X_train, y_train, num_cols, cat_cols = train_model(df)
    
    # Navigation
    page = st.sidebar.radio(
        "📍 Navigation",
        ["🏠 Home", "🔮 Predict Happiness", "📊 Data Insights", "ℹ️ About"]
    )
    
    # =====================================================
    # PAGE: HOME
    # =====================================================
    if page == "🏠 Home":
        # Title with animation
        st.markdown("""
        <div style="text-align: center;">
            <h1>😊 What Makes You Happy? 😊</h1>
            <p style="font-size: 1.3rem; color: #6c5ce7; font-weight: bold;">
                ✨ Discover Your Happiness Factors with AI ✨
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Welcome Section
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("""
            <div style="text-align: center; background: linear-gradient(135deg, rgba(255,107,157,0.1) 0%, rgba(102,126,234,0.1) 100%); padding: 2rem; border-radius: 15px;">
                <h3 style="color: #667eea;">🎯 Welcome! 👋</h3>
                <p style="font-size: 1.1rem; color: #2d3436;">
                    This app helps you understand <b>what factors influence your happiness</b> 
                    using advanced machine learning techniques trained on 262 real survey responses.
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # What This App Does
        st.markdown("<h2 style='text-align: center; color: #667eea;'>✨ What This App Does ✨</h2>", unsafe_allow_html=True)
        
        feature1, feature2, feature3 = st.columns(3)
        
        with feature1:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); padding: 1.5rem; border-radius: 15px; text-align: center; color: white; height: 150px; display: flex; flex-direction: column; justify-content: center;">
                <h3 style="color: white; font-size: 2rem;">🔮</h3>
                <h4 style="color: white;">Predict</h4>
                <p style="color: white; font-size: 0.9rem;">Get happiness predictions based on your lifestyle</p>
            </div>
            """, unsafe_allow_html=True)
        
        with feature2:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); padding: 1.5rem; border-radius: 15px; text-align: center; color: white; height: 150px; display: flex; flex-direction: column; justify-content: center;">
                <h3 style="color: white; font-size: 2rem;">📊</h3>
                <h4 style="color: white;">Analyze</h4>
                <p style="color: white; font-size: 0.9rem;">Explore happiness patterns in real data</p>
            </div>
            """, unsafe_allow_html=True)
        
        with feature3:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%); padding: 1.5rem; border-radius: 15px; text-align: center; color: white; height: 150px; display: flex; flex-direction: column; justify-content: center;">
                <h3 style="color: white; font-size: 2rem;">💡</h3>
                <h4 style="color: white;">Recommend</h4>
                <p style="color: white; font-size: 0.9rem;">Get personalized life improvement tips</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Key Metrics
        st.markdown("<h2 style='text-align: center; color: #667eea;'>📈 By The Numbers 📈</h2>", unsafe_allow_html=True)
        
        metric1, metric2, metric3, metric4 = st.columns(4)
        
        with metric1:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 1.5rem; border-radius: 15px; text-align: center; color: white;">
                <h2 style="color: white; margin: 0;">📊</h2>
                <h3 style="color: white; margin: 0.5rem 0;">{len(df)}</h3>
                <p style="color: white; margin: 0;">Respondents</p>
            </div>
            """, unsafe_allow_html=True)
        
        with metric2:
            happy_count = (df["Overall_Happiness"] >= 3).sum()
            happy_pct = happy_count/len(df)*100
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); padding: 1.5rem; border-radius: 15px; text-align: center; color: white;">
                <h2 style="color: white; margin: 0;">😊</h2>
                <h3 style="color: white; margin: 0.5rem 0;">{happy_pct:.0f}%</h3>
                <p style="color: white; margin: 0;">Happy People</p>
            </div>
            """, unsafe_allow_html=True)
        
        with metric3:
            avg_happiness = df["Overall_Happiness"].mean()
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%); padding: 1.5rem; border-radius: 15px; text-align: center; color: white;">
                <h2 style="color: white; margin: 0;">⭐</h2>
                <h3 style="color: white; margin: 0.5rem 0;">{avg_happiness:.2f}/5</h3>
                <p style="color: white; margin: 0;">Avg Happiness</p>
            </div>
            """, unsafe_allow_html=True)
        
        with metric4:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #feca57 0%, #ff9ff3 100%); padding: 1.5rem; border-radius: 15px; text-align: center; color: white;">
                <h2 style="color: white; margin: 0;">🎯</h2>
                <h3 style="color: white; margin: 0.5rem 0;">95.76%</h3>
                <p style="color: white; margin: 0;">Model Accuracy</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Call to Action
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(102,126,234,0.1) 0%, rgba(245,87,108,0.1) 100%); padding: 2rem; border-radius: 15px; text-align: center; border: 2px dashed #667eea;">
            <h3 style="color: #667eea;">🚀 Ready to Discover Your Happiness?</h3>
            <p style="font-size: 1.1rem; color: #2d3436;">
                Navigate to <b>🔮 Predict Happiness</b> to get started!
            </p>
            <p style="color: #6c5ce7; font-size: 0.9rem;">It takes just 2 minutes to complete the survey</p>
        </div>
        """, unsafe_allow_html=True)
    
    # =====================================================
    # PAGE: PREDICT HAPPINESS
    # =====================================================
    elif page == "🔮 Predict Happiness":
        st.markdown("""
        <div style="text-align: center;">
            <h1 style="color: #667eea;">🔮 Predict Your Happiness 🔮</h1>
            <p style="font-size: 1.2rem; color: #f5576c;">Fill in your lifestyle details to get a personalized prediction!</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        with st.form("happiness_form"):
            st.markdown("<h3 style='color: #667eea; text-align: center;'>📝 Tell Us About Yourself 📝</h3>", unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("<div style='background: linear-gradient(135deg, rgba(102,126,234,0.1) 0%, rgba(118,75,162,0.1) 100%); padding: 1.5rem; border-radius: 10px;'>", unsafe_allow_html=True)
                age = st.slider("👤 Age", 18, 70, 25)
                gender = st.selectbox("🎀 Gender", df["Gender"].unique())
                income = st.select_slider(
                    "💰 Annual Income (Lakhs)",
                    options=["Less than 2", "2-6", "6-12", "More than 12"]
                )
                residence = st.selectbox("🏠 Current Residence", df["Current_Residence"].unique())
                st.markdown("</div>", unsafe_allow_html=True)
            
            with col2:
                st.markdown("<div style='background: linear-gradient(135deg, rgba(79,172,254,0.1) 0%, rgba(0,242,254,0.1) 100%); padding: 1.5rem; border-radius: 10px;'>", unsafe_allow_html=True)
                student = st.selectbox("🎓 Student?", df["Student"].unique())
                family = st.selectbox("👨‍👩‍👧 Stay with Family?", df["Stay_with_family"].unique())
                health_affect = st.slider(
                    "🏥 Health Impact on Happiness (1-5)",
                    1, 5, 3
                )
                st.markdown("</div>", unsafe_allow_html=True)
            
            st.markdown("---")
            st.markdown("<h3 style='color: #f5576c; text-align: center;'>⏰ Time Allocation ⏰</h3>", unsafe_allow_html=True)
            
            col3, col4 = st.columns(2)
            
            with col3:
                st.markdown("<div style='background: linear-gradient(135deg, rgba(67,233,123,0.1) 0%, rgba(56,249,215,0.1) 100%); padding: 1.5rem; border-radius: 10px;'>", unsafe_allow_html=True)
                study_time = st.slider("💼 Study/Work Time (hrs/day)", 0, 12, 4)
                hobbies_time = st.slider("🎨 Hobbies Time (hrs/day)", 0, 12, 2)
                personal_time = st.slider("🧘 Personal Time (hrs/day)", 0, 12, 1)
                st.markdown("</div>", unsafe_allow_html=True)
            
            with col4:
                st.markdown("<div style='background: linear-gradient(135deg, rgba(240,147,251,0.1) 0%, rgba(245,87,108,0.1) 100%); padding: 1.5rem; border-radius: 10px;'>", unsafe_allow_html=True)
                family_time = st.slider("👨‍👩‍👧 Family Time (hrs/day)", 0, 12, 2)
                partner_time = st.slider("💑 Partner Time (hrs/day)", 0, 12, 1)
                friends_time = st.slider("👥 Friends Time (hrs/day)", 0, 12, 1)
                st.markdown("</div>", unsafe_allow_html=True)
            
            # Map income
            income_map = {
                "Less than 2": 1.0,
                "2-6": 4.0,
                "6-12": 9.0,
                "More than 12": 15.0
            }
            
            st.markdown("---")
            
            col_submit = st.columns([1, 1, 1])
            with col_submit[1]:
                submit = st.form_submit_button("🎯 Predict My Happiness! 🎯", use_container_width=True)
        
        if submit:
            # Create input dataframe
            user_data = pd.DataFrame({
                "Age": [age],
                "Gender": [gender],
                "Annual_Income": [income_map[income]],
                "Current_Residence": [residence],
                "Student": [student],
                "Stay_with_family": [family],
                "Study_time": [study_time],
                "Hobbies_time": [hobbies_time],
                "Personal_needs": [personal_time],
                "Family_time": [family_time],
                "Partner_time": [partner_time],
                "Friends_time": [friends_time],
                "Health_affect_happiness": [health_affect]
            })
            
            # Make prediction
            prediction = clf.predict(user_data)[0]
            prediction_proba = clf.predict_proba(user_data)[0]
            
            # Display results with colorful styling
            st.markdown("---")
            st.markdown("<h2 style='text-align: center; color: #667eea;'>🎉 Your Prediction 🎉</h2>", unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                if prediction == 1:
                    st.markdown("""
                    <div style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%); padding: 2rem; border-radius: 20px; text-align: center; box-shadow: 0 10px 30px rgba(0,0,0,0.2);">
                        <h1 style="color: white; font-size: 3rem; margin: 0;">😊</h1>
                        <h2 style="color: white; margin: 1rem 0;">You're Predicted to be HAPPY! 🎉</h2>
                        <p style="color: white; font-size: 1.1rem; margin: 0;">Your lifestyle choices are supporting your well-being!</p>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div style="background: linear-gradient(135deg, #feca57 0%, #ff9ff3 100%); padding: 2rem; border-radius: 20px; text-align: center; box-shadow: 0 10px 30px rgba(0,0,0,0.2);">
                        <h1 style="color: white; font-size: 3rem; margin: 0;">😔</h1>
                        <h2 style="color: white; margin: 1rem 0;">Room for Improvement 💭</h2>
                        <p style="color: white; font-size: 1.1rem; margin: 0;">Consider making some lifestyle changes to boost your happiness!</p>
                    </div>
                    """, unsafe_allow_html=True)
            
            with col2:
                confidence = max(prediction_proba) * 100
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 2rem; border-radius: 20px; text-align: center; box-shadow: 0 10px 30px rgba(0,0,0,0.2);">
                    <h2 style="color: white; margin: 0;">🎯</h2>
                    <h3 style="color: white; margin: 0.5rem 0;">Confidence</h3>
                    <h2 style="color: white; font-size: 2.5rem; margin: 0.5rem 0;">{confidence:.1f}%</h2>
                    <p style="color: white; margin: 0;">Model certainty</p>
                </div>
                """, unsafe_allow_html=True)
            
            # Show probability breakdown
            st.markdown("---")
            st.markdown("<h3 style='color: #f5576c; text-align: center;'>📊 Detailed Breakdown 📊</h3>", unsafe_allow_html=True)
            
            prob_col1, prob_col2 = st.columns(2)
            with prob_col1:
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, rgba(67,233,123,0.2) 0%, rgba(56,249,215,0.2) 100%); padding: 1.5rem; border-radius: 15px; border-left: 5px solid #43e97b;">
                    <h4 style="color: #43e97b; margin-top: 0;">😊 Happy Probability</h4>
                    <h2 style="color: #43e97b; margin: 0.5rem 0;">{prediction_proba[1]*100:.1f}%</h2>
                </div>
                """, unsafe_allow_html=True)
            
            with prob_col2:
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, rgba(255,165,0,0.2) 0%, rgba(255,69,0,0.2) 100%); padding: 1.5rem; border-radius: 15px; border-left: 5px solid #ff9800;">
                    <h4 style="color: #ff9800; margin-top: 0;">😔 Less Happy Probability</h4>
                    <h2 style="color: #ff9800; margin: 0.5rem 0;">{prediction_proba[0]*100:.1f}%</h2>
                </div>
                """, unsafe_allow_html=True)
            
            # Recommendations
            st.markdown("---")
            st.markdown("<h2 style='text-align: center; color: #667eea;'>💡 Smart Recommendations 💡</h2>", unsafe_allow_html=True)
            
            recommendations = []
            
            if family_time < 2:
                recommendations.append(("🏡", "Spend more quality time with family", "Target: 2+ hours/day", "#43e97b"))
            if friends_time < 1:
                recommendations.append(("👥", "Increase social time with friends", "You're isolated! Try meetups", "#667eea"))
            if hobbies_time < 2 and personal_time < 1:
                recommendations.append(("🎨", "Make time for hobbies & self-care", "Balance work with fun!", "#f5576c"))
            if health_affect > 3:
                recommendations.append(("🏥", "Focus on health and wellness", "Exercise boosts happiness!", "#feca57"))
            if study_time > 10 and (family_time + friends_time + hobbies_time) < 4:
                recommendations.append(("⚖️", "Work on work-life balance", "You're overworked!", "#ff9ff3"))
            
            if not recommendations:
                recommendations.append(("✨", "Excellent lifestyle balance!", "Keep it up! You're doing great!", "#43e97b"))
            
            for i, (emoji, title, desc, color) in enumerate(recommendations):
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, rgba({color if color.startswith('#') else '67,233,123'},0.1) 0%, rgba({color if color.startswith('#') else '56,249,215'},0.1) 100%); padding: 1.5rem; border-radius: 15px; border-left: 5px solid {color}; margin: 0.5rem 0;">
                    <h4 style="color: {color}; margin-top: 0;">{emoji} {title}</h4>
                    <p style="color: #2d3436; margin: 0.5rem 0; font-size: 0.95rem;"><b>{desc}</b></p>
                </div>
                """, unsafe_allow_html=True)
    
    # =====================================================
    # PAGE: DATA INSIGHTS
    # =====================================================
    elif page == "📊 Data Insights":
        st.markdown("""
        <div style="text-align: center;">
            <h1 style="color: #667eea;">📊 Happiness Analytics 📊</h1>
            <p style="font-size: 1.2rem; color: #f5576c;">Explore patterns in real happiness data</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        tab1, tab2, tab3, tab4 = st.tabs(["📈 Overview", "📊 Distributions", "🔗 Correlations", "⚖️ Comparisons"])
        
        with tab1:
            st.markdown("<h3 style='color: #667eea;'>🎯 Key Statistics</h3>", unsafe_allow_html=True)
            
            stat1, stat2, stat3 = st.columns(3)
            with stat1:
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 1.5rem; border-radius: 15px; text-align: center; color: white;">
                    <h3 style="margin: 0;">📈 Average</h3>
                    <h2 style="margin: 0.5rem 0;">{df['Overall_Happiness'].mean():.2f}/5</h2>
                </div>
                """, unsafe_allow_html=True)
            with stat2:
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%); padding: 1.5rem; border-radius: 15px; text-align: center; color: white;">
                    <h3 style="margin: 0;">📊 Median</h3>
                    <h2 style="margin: 0.5rem 0;">{df['Overall_Happiness'].median():.1f}/5</h2>
                </div>
                """, unsafe_allow_html=True)
            with stat3:
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); padding: 1.5rem; border-radius: 15px; text-align: center; color: white;">
                    <h3 style="margin: 0;">📉 Std Dev</h3>
                    <h2 style="margin: 0.5rem 0;">{df['Overall_Happiness'].std():.2f}</h2>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown("<h3 style='color: #667eea; margin-top: 2rem;'>📉 Happiness Distribution</h3>", unsafe_allow_html=True)
            fig, ax = plt.subplots(figsize=(10, 5))
            ax.set_facecolor('#f0f2f6')
            fig.patch.set_facecolor('white')
            colors_bar = ['#667eea', '#764ba2', '#f093fb', '#f5576c', '#43e97b']
            sns.countplot(x=df["Overall_Happiness"], color="#667eea", ax=ax, palette=colors_bar)
            ax.set_title("Overall Happiness Distribution", fontsize=14, fontweight='bold', color='#667eea')
            ax.set_xlabel("Happiness Level", fontsize=12, fontweight='bold')
            ax.set_ylabel("Count", fontsize=12, fontweight='bold')
            ax.grid(axis='y', alpha=0.3)
            st.pyplot(fig)
        
        with tab2:
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("<h3 style='color: #f5576c;'>👤 Age Distribution</h3>", unsafe_allow_html=True)
                fig, ax = plt.subplots(figsize=(8, 5))
                ax.set_facecolor('#f0f2f6')
                fig.patch.set_facecolor('white')
                sns.histplot(df["Age"], kde=True, color="#667eea", ax=ax, bins=15)
                ax.set_title("Age of Respondents", fontsize=12, fontweight='bold', color='#667eea')
                ax.grid(axis='y', alpha=0.3)
                st.pyplot(fig)
            with col2:
                st.markdown("<h3 style='color: #f5576c;'>💰 Income Distribution</h3>", unsafe_allow_html=True)
                fig, ax = plt.subplots(figsize=(8, 5))
                ax.set_facecolor('#f0f2f6')
                fig.patch.set_facecolor('white')
                sns.histplot(df["Annual_Income"], kde=True, color="#43e97b", ax=ax, bins=15)
                ax.set_title("Annual Income Distribution", fontsize=12, fontweight='bold', color='#43e97b')
                ax.grid(axis='y', alpha=0.3)
                st.pyplot(fig)
        
        with tab3:
            st.markdown("<h3 style='color: #f5576c;'>🔗 Feature Correlations with Happiness</h3>", unsafe_allow_html=True)
            numeric_cols_corr = df.select_dtypes(include=[np.number]).columns
            corr_with_happiness = df[numeric_cols_corr].corr()["Overall_Happiness"].sort_values(ascending=False)
            
            fig, ax = plt.subplots(figsize=(10, 6))
            ax.set_facecolor('#f0f2f6')
            fig.patch.set_facecolor('white')
            colors_corr = ['#43e97b' if x > 0 else '#f5576c' for x in corr_with_happiness.values]
            corr_with_happiness.plot(kind="barh", color=colors_corr, ax=ax)
            ax.set_title("Feature Correlation with Happiness", fontsize=14, fontweight='bold', color='#667eea')
            ax.set_xlabel("Correlation Coefficient", fontsize=12, fontweight='bold')
            ax.grid(axis='x', alpha=0.3)
            st.pyplot(fig)
        
        with tab4:
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("<h3 style='color: #f5576c;'>👫 Happiness by Gender</h3>", unsafe_allow_html=True)
                fig, ax = plt.subplots(figsize=(8, 5))
                ax.set_facecolor('#f0f2f6')
                fig.patch.set_facecolor('white')
                sns.barplot(data=df, x="Gender", y="Overall_Happiness", ax=ax, palette=['#667eea', '#f5576c', '#43e97b'])
                ax.set_title("Average Happiness by Gender", fontsize=12, fontweight='bold', color='#667eea')
                ax.set_ylabel("Happiness Level", fontsize=11, fontweight='bold')
                ax.grid(axis='y', alpha=0.3)
                st.pyplot(fig)
            with col2:
                st.markdown("<h3 style='color: #f5576c;'>🏠 Happiness by Residence</h3>", unsafe_allow_html=True)
                fig, ax = plt.subplots(figsize=(8, 5))
                ax.set_facecolor('#f0f2f6')
                fig.patch.set_facecolor('white')
                sns.barplot(data=df, x="Current_Residence", y="Overall_Happiness", ax=ax, palette=['#43e97b', '#667eea', '#f5576c'])
                ax.set_title("Average Happiness by Residence", fontsize=12, fontweight='bold', color='#43e97b')
                ax.set_ylabel("Happiness Level", fontsize=11, fontweight='bold')
                ax.grid(axis='y', alpha=0.3)
                st.pyplot(fig)
    
    # =====================================================
    # PAGE: ABOUT
    # =====================================================
    elif page == "ℹ️ About":
        st.markdown("""
        <div style="text-align: center;">
            <h1 style="color: #667eea;">ℹ️ About This Project ℹ️</h1>
            <p style="font-size: 1.2rem; color: #f5576c;">Understanding happiness through data science</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Project Details
        st.markdown("<h2 style='color: #667eea;'>🎓 Project Details</h2>", unsafe_allow_html=True)
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(102,126,234,0.1) 0%, rgba(118,75,162,0.1) 100%); padding: 1.5rem; border-radius: 15px; border-left: 5px solid #667eea;">
            <h3 style="color: #667eea; margin-top: 0;">📚 Title</h3>
            <p><b>Understanding What Makes You Happy — A Machine Learning Approach</b></p>
            
            <h3 style="color: #667eea;">👥 Researchers</h3>
            <p><b>Avisweta De</b> & <b>Moumita Paul</b></p>
            
            <h3 style="color: #667eea;">📊 Dataset</h3>
            <ul style="margin-bottom: 0;">
                <li><b>262 survey responses</b></li>
                <li><b>14 features</b> covering lifestyle, habits, and well-being</li>
                <li>Focus areas: Work-life balance, Social interactions, Health, Income</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Model Information
        st.markdown("<h2 style='color: #667eea;'>🤖 Machine Learning Model</h2>", unsafe_allow_html=True)
        
        model_col1, model_col2 = st.columns(2)
        
        with model_col1:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 1.5rem; border-radius: 15px; color: white;">
                <h3 style="color: white; margin-top: 0;">⚙️ Algorithm</h3>
                <p style="margin: 0.5rem 0;"><b>Random Forest Classifier</b></p>
                <p style="margin: 0.5rem 0; font-size: 0.9rem;">300 estimators, max depth 15, balanced class weights</p>
            </div>
            """, unsafe_allow_html=True)
        
        with model_col2:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); padding: 1.5rem; border-radius: 15px; color: white;">
                <h3 style="color: white; margin-top: 0;">📈 Performance</h3>
                <p style="margin: 0.5rem 0;"><b>Accuracy: 95.76%</b></p>
                <p style="margin: 0.5rem 0; font-size: 0.9rem;">Trained on 262 samples with balanced metrics</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Key Findings
        st.markdown("<h2 style='color: #667eea;'>🔍 Key Findings</h2>", unsafe_allow_html=True)
        
        finding_col1, finding_col2, finding_col3 = st.columns(3)
        
        with finding_col1:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%); padding: 1.5rem; border-radius: 15px; color: white;">
                <h3 style="color: white; margin-top: 0;">👨‍👩‍👧</h3>
                <p style="margin: 0.5rem 0;"><b>Family Time</b></p>
                <p style="margin: 0; font-size: 0.9rem;">Strong predictor of happiness</p>
            </div>
            """, unsafe_allow_html=True)
        
        with finding_col2:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); padding: 1.5rem; border-radius: 15px; color: white;">
                <h3 style="color: white; margin-top: 0;">⚖️</h3>
                <p style="margin: 0.5rem 0;"><b>Work-Life Balance</b></p>
                <p style="margin: 0; font-size: 0.9rem;">Significantly impacts well-being</p>
            </div>
            """, unsafe_allow_html=True)
        
        with finding_col3:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #feca57 0%, #ff9ff3 100%); padding: 1.5rem; border-radius: 15px; color: white;">
                <h3 style="color: white; margin-top: 0;">👥</h3>
                <p style="margin: 0.5rem 0;"><b>Social Interactions</b></p>
                <p style="margin: 0; font-size: 0.9rem;">Crucial for happiness</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Features
        st.markdown("<h2 style='color: #667eea;'>📋 Features Analyzed</h2>", unsafe_allow_html=True)
        
        feature_col1, feature_col2 = st.columns(2)
        
        with feature_col1:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(102,126,234,0.1) 0%, rgba(118,75,162,0.1) 100%); padding: 1.5rem; border-radius: 15px; border-left: 5px solid #667eea;">
                <h4 style="color: #667eea; margin-top: 0;">👤 Demographics</h4>
                <ul style="margin: 0.5rem 0; padding-left: 1.5rem;">
                    <li>Age</li>
                    <li>Gender</li>
                    <li>Annual Income</li>
                    <li>Residence Type</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
        
        with feature_col2:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(79,172,254,0.1) 0%, rgba(0,242,254,0.1) 100%); padding: 1.5rem; border-radius: 15px; border-left: 5px solid #4facfe;">
                <h4 style="color: #4facfe; margin-top: 0;">⏰ Time Allocation</h4>
                <ul style="margin: 0.5rem 0; padding-left: 1.5rem;">
                    <li>Study/Work Time</li>
                    <li>Family Time</li>
                    <li>Friends Time</li>
                    <li>Hobbies & Personal Time</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Use Cases
        st.markdown("<h2 style='color: #667eea;'>💼 Use Cases</h2>", unsafe_allow_html=True)
        
        use_col1, use_col2, use_col3 = st.columns(3)
        
        with use_col1:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 1.5rem; border-radius: 15px; color: white;">
                <h3 style="color: white; font-size: 1.5rem; margin-top: 0;">🧑</h3>
                <h4 style="color: white; margin: 0.5rem 0;">Personal</h4>
                <p style="margin: 0; font-size: 0.9rem;">Self-assessment & life planning</p>
            </div>
            """, unsafe_allow_html=True)
        
        with use_col2:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%); padding: 1.5rem; border-radius: 15px; color: white;">
                <h3 style="color: white; font-size: 1.5rem; margin-top: 0;">🏢</h3>
                <h4 style="color: white; margin: 0.5rem 0;">Corporate HR</h4>
                <p style="margin: 0; font-size: 0.9rem;">Employee satisfaction evaluation</p>
            </div>
            """, unsafe_allow_html=True)
        
        with use_col3:
            st.markdown("""
            <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); padding: 1.5rem; border-radius: 15px; color: white;">
                <h3 style="color: white; font-size: 1.5rem; margin-top: 0;">⚕️</h3>
                <h4 style="color: white; margin: 0.5rem 0;">Mental Health</h4>
                <p style="margin: 0; font-size: 0.9rem;">Initial screening & wellness</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Future Enhancements
        st.markdown("<h2 style='color: #667eea;'>🚀 Future Roadmap</h2>", unsafe_allow_html=True)
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(245,87,108,0.1) 0%, rgba(240,147,251,0.1) 100%); padding: 1.5rem; border-radius: 15px; border-left: 5px solid #f5576c;">
            <ul style="margin: 0; padding-left: 2rem;">
                <li><b>📈 Larger Datasets</b> - More samples for better generalization</li>
                <li><b>🤖 NLP Analysis</b> - Sentiment analysis of text responses</li>
                <li><b>☁️ Cloud Deployment</b> - Share with the world</li>
                <li><b>📱 Mobile App</b> - Happiness tracking on-the-go</li>
                <li><b>🔗 API Integration</b> - Connect with health tracking apps</li>
                <li><b>👥 Community</b> - Benchmark against peers</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

except FileNotFoundError:
    st.error("❌ Error: 'project data.csv' not found. Please ensure the data file is in the same directory.")
    st.info("📁 Make sure 'project data.csv' exists in: `c:/Users/avisw/Desktop/Git project/What makes you happy/`")
except Exception as e:
    st.error(f"❌ An error occurred: {str(e)}")
    st.info("💡 Please check that all dependencies are installed and the data format is correct.")

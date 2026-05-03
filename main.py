import streamlit as st
import pandas as pd
import datetime
import os
import random

# 1. Page settings
st.set_page_config(
    page_title="Student Voice Portal", 
    page_icon="📢", 
    layout="wide"
)

# 2. --- 🎨 ADVANCED PROFESSIONAL UI DESIGN ---
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800&display=swap');

    /* Background: Professional University Image with Soft Shading */
    .stApp {
        background-image: linear-gradient(rgba(255, 255, 255, 0.82), rgba(255, 255, 255, 0.82)), 
                          url("https://images.unsplash.com/photo-1523050853061-8c44f41d6808?q=80&w=1920");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        font-family: 'Poppins', sans-serif;
    }
    
    /* Header Section - BIG & BOLD */
    .main-title {
        color: #1a3a5f;
        text-align: center;
        font-size: 75px; /* Size increased significantly */
        font-weight: 800;
        margin-bottom: 0px;
        text-transform: uppercase;
        letter-spacing: 4px;
        text-shadow: 2px 2px 10px rgba(0,0,0,0.1);
    }
    .sub-title {
        color: #b8860b;
        text-align: center;
        font-size: 26px;
        font-weight: 500;
        margin-bottom: 40px;
        letter-spacing: 1px;
    }

    /* Professional Instruction Box */
    .instruction-card {
        background-color: #1a3a5f;
        color: white;
        padding: 25px;
        border-radius: 20px;
        box-shadow: 0 10px 20px rgba(0,0,0,0.2);
        margin-bottom: 20px;
    }

    /* White Form Cards - Sharp and Clean */
    div[data-testid="stForm"], div.stDataFrame {
        background-color: white;
        border-radius: 25px;
        padding: 40px;
        box-shadow: 0 15px 45px rgba(0,0,0,0.1);
        border: none;
    }

    /* Primary Buttons */
    .stButton>button {
        background: linear-gradient(45deg, #1a3a5f, #2c5282) !important;
        color: white !important;
        border-radius: 50px !important;
        padding: 12px 40px !important;
        font-weight: 700 !important;
        font-size: 18px !important;
        width: 100%;
        border: none !important;
        transition: 0.4s ease;
    }
    .stButton>button:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 20px rgba(26, 58, 95, 0.4);
    }
    
    /* Modern Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 30px;
        justify-content: center;
    }
    .stTabs [data-baseweb="tab"] {
        font-size: 20px;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# 3. Headers
st.markdown("<p class='main-title'>📢 STUDENT VOICE</p>", unsafe_allow_html=True)
st.markdown("<p class='sub-title'>Empowering Campus Through Digital Solutions</p>", unsafe_allow_html=True)

file_path = "complaints_data.csv"
tab1, tab2, tab3 = st.tabs(["📝 New Complaint", "🔍 Track SV ID Status", "🔐 Admin Login"])

# --- TAB 1: FORM & INSTRUCTIONS ---
with tab1:
    col_info, col_form = st.columns([1, 2.2])
    
    with col_info:
        st.markdown("""
        <div class='instruction-card'>
            <h3 style='color: #FFD700; margin-top:0;'>📌 Important Guide</h3>
            <p style='font-size: 16px;'>1. Fill all mandatory fields marked with (*).</p>
            <p style='font-size: 16px;'>2. Use your <b>Correct Roll No.</b> for verification.</p>
            <p style='font-size: 16px;'>3. After submission, save your <b>SV ID</b> carefully.</p>
            <p style='font-size: 16px;'>4. Our team typically responds within 24-48 hours.</p>
        </div>
        """, unsafe_allow_html=True)
        st.warning("⚠️ Note: Multiple submissions for the same issue may delay processing.")

    with col_form:
        with st.form("professional_form", clear_on_submit=True):
            f1, f2 = st.columns(2)
            with f1:
                name = st.text_input("Full Name*")
                roll = st.text_input("University Roll No.*")
            with f2:
                phone = st.text_input("Mobile Number")
                cat = st.selectbox("Issue Category", ["Hostel", "Transport", "Academic", "Infrastructure", "Other"])
            
            msg = st.text_area("Detailed Description of Issue*")
            
            st.markdown("<br>", unsafe_allow_html=True)
            if st.form_submit_button("🚀 SUBMIT NOW"):
                if name and roll and msg:
                    sv_id = f"SV ID-{random.randint(100000, 999999)}"
                    new_data = pd.DataFrame({
                        "Tracking ID": [sv_id], 
                        "Time": [datetime.datetime.now().strftime("%Y-%m-%d %H:%M")], 
                        "Name": [name], "Roll No": [roll], "Phone": [phone], 
                        "Category": [cat], "Problem": [msg], "Status": ["Pending ⏳"]
                    })
                    if not os.path.isfile(file_path): new_data.to_csv(file_path, index=False)
                    else: new_data.to_csv(file_path, mode='a', index=False, header=False)
                    st.success(f"✅ Complaint Registered! Tracking ID: **{sv_id}**")
                else:
                    st.error("⚠️ All required fields (*) must be filled.")

# --- TAB 2: TRACKING ---
with tab2:
    st.markdown("<h2 style='text-align: center; color: #1a3a5f;'>🔍 Check Your Status</h2>", unsafe_allow_html=True)
    t_c1, t_c2, t_c3 = st.columns([1, 1.5, 1])
    with t_c2:
        search_id = st.text_input("Enter your SV ID (e.g., SV ID-123456)")
        if st.button("TRACK NOW"):
            if os.path.isfile(file_path):
                df = pd.read_csv(file_path)
                res = df[df["Tracking ID"] == search_id]
                if not res.empty:
                    st.success(f"Current Status: **{res.iloc[0]['Status']}**")
                    st.info("Check back later if status is still 'Pending'.")
                else:
                    st.error("❌ ID not found in system.")
            else:
                st.warning("System database is empty.")

# --- TAB 3: ADMIN ---
with tab3:
    st.markdown("<h2 style='text-align: center; color: #1a3a5f;'>🔐 Staff Access</h2>", unsafe_allow_html=True)
    p_col1, p_col2, p_col3 = st.columns([1, 1.2, 1])
    with p_col2:
        pwd = st.text_input("Enter Admin Password", type="password")
        if pwd == "admin123":
            if os.path.isfile(file_path):
                df = pd.read_csv(file_path)
                st.write("Double-click on 'Status' to update it:")
                edited = st.data_editor(df, use_container_width=True)
                if st.button("💾 SAVE DATABASE"):
                    edited.to_csv(file_path, index=False)
                    st.success("Changes deployed successfully!")
            else:
                st.info("No complaints to display.")
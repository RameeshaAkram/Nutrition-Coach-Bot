import streamlit as st
from dotenv import load_dotenv
import os
from google import genai
import time

# Load environment variables
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    st.error("API key not found in .env file")
    st.stop()

# Initialize Gemini client
client = genai.Client()

# --- Streamlit App Layout ---
st.set_page_config(
    page_title="Nutrition Coach Bot", 
    page_icon="🥗", 
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for styling
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        color: #2E8B57;
        text-align: center;
    }
    .sub-header {
        color: #2E8B57;
        font-weight: 600;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border: none;
        padding: 12px 24px;
        border-radius: 8px;
        font-weight: bold;
        width: 100%;
    }
    .stButton>button:hover {
        background-color: #2E8B57;
        color: white;
    }
    .info-box {
        background-color: #f0f8f0;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #4CAF50;
        margin-bottom: 15px;
    }
    .bmi-result {
        font-size: 1.2rem;
        font-weight: bold;
        color: #2E8B57;
        padding: 10px;
        background-color: #f0f8f0;
        border-radius: 8px;
        text-align: center;
    }
    .success-message {
        padding: 15px;
        background-color: #d4edda;
        color: #155724;
        border-radius: 8px;
        margin: 15px 0;
    }
    .budget-indicator {
        padding: 10px;
        border-radius: 8px;
        text-align: center;
        font-weight: bold;
        margin-top: 10px;
    }
    .budget-low {
        background-color: #FFE6E6;
        color: #D32F2F;
    }
    .budget-medium {
        background-color: #FFF4E5;
        color: #F57C00;
    }
    .budget-high {
        background-color: #E8F5E9;
        color: #2E7D32;
    }
    </style>
    """, unsafe_allow_html=True)

# Header Section
st.markdown('<h1 class="main-header">🥗 Nutrition Coach Bot</h1>', unsafe_allow_html=True)
st.markdown("""
    <div style='text-align: center; margin-bottom: 30px;'>
    Get a personalized nutrition and lifestyle plan tailored to your profile and goals
    </div>
    """, unsafe_allow_html=True)

# Info Box
st.markdown("""
    <div class="info-box">
    ℹ️ Please provide accurate information for the best personalized recommendations. 
    All your data is kept private and secure.
    </div>
    """, unsafe_allow_html=True)

# --- User Inputs ---
st.markdown('<h3 class="sub-header">📋 Personal Information</h3>', unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    age = st.number_input("**Age**", min_value=10, max_value=100, step=1, 
                         help="Enter your current age")
    gender = st.selectbox("**Gender**", ["Male", "Female", "Other"])

with col2:
    goal = st.selectbox(
        "**Main Goal**",
        ["Weight Loss", "Muscle Gain", "Energy Levels", "Weight Gain", "Maintenance"],
        help="Select your primary health and nutrition goal"
    )
    activity_level = st.selectbox(
        "**Activity Level**",
        ["Sedentary", "Lightly Active", "Moderately Active", "Very Active"]
    )

# Height section
st.markdown("**Height**")
height_col1, height_col2 = st.columns([1, 1])
with height_col1:
    height_feet = st.number_input("Feet", min_value=3, max_value=8, step=1, value=5)
with height_col2:
    height_inches = st.number_input("Inches", min_value=0, max_value=11, step=1, value=6)

# Convert to cm
height = round((height_feet * 30.48) + (height_inches * 2.54), 1)
st.markdown(f"<div class='bmi-result'>📏 Your height: {height_feet} ft {height_inches} in = {height} cm</div>", 
            unsafe_allow_html=True)

# Weight input
weight = st.number_input("**Weight (kg)**", min_value=30, max_value=250, step=1,
                        help="Enter your current weight in kilograms")

# BMI Calculation
bmi = None
bmi_category = ""
if weight > 0 and height > 0:
    height_m = height / 100  # convert cm → meters
    bmi = round(weight / (height_m ** 2), 1)
    
    # BMI interpretation
    if bmi < 18.5:
        bmi_category = "Underweight"
    elif 18.5 <= bmi < 25:
        bmi_category = "Normal weight"
    elif 25 <= bmi < 30:
        bmi_category = "Overweight"
    else:
        bmi_category = "Obese"
        
    st.markdown(f"<div class='bmi-result'>🧮 Your BMI: {bmi} ({bmi_category})</div>", 
                unsafe_allow_html=True)

# Budget section
st.markdown('<h3 class="sub-header">💰 Weekly Food Budget</h3>', unsafe_allow_html=True)

budget = st.slider(
    "**Weekly food budget (in USD)**", 
    min_value=20, 
    max_value=300, 
    value=100, 
    step=5,
    help="Select your weekly budget for groceries and food"
)

# Display budget indicator
if budget < 50:
    budget_level = "Low"
    budget_class = "budget-low"
elif budget < 100:
    budget_level = "Medium"
    budget_class = "budget-medium"
else:
    budget_level = "High"
    budget_class = "budget-high"

st.markdown(f"<div class='budget-indicator {budget_class}'>💰 Your budget level: {budget_level} (${budget}/week)</div>", 
            unsafe_allow_html=True)

# Additional preferences
st.markdown('<h3 class="sub-header">🍽️ Dietary Preferences</h3>', unsafe_allow_html=True)

col3, col4 = st.columns(2)
with col3:
    food_preferences = st.selectbox(
        "**Dietary Preference**",
        ["No Preference", "Vegetarian", "Vegan", "Non-Vegetarian", "Gluten-Free", "Lactose-Free"]
    )
    meals_per_day = st.slider("**Meals per Day**", min_value=3, max_value=6, value=3)

with col4:
    plan_days = st.number_input("**Plan Duration (days)**", min_value=3, max_value=30, step=1, value=7)
    lifestyle_factors = st.text_input("**Lifestyle factors**", "", 
                                     placeholder="e.g., smoker, alcohol use, stress levels")

# Optional information
st.markdown('<h3 class="sub-header">⚕️ Additional Information (Optional)</h3>', unsafe_allow_html=True)

existing_conditions = st.text_area("**Existing health conditions**", "", 
                                  placeholder="e.g., diabetes, hypertension, thyroid issues")
allergies = st.text_input("**Food Allergies**", "", placeholder="comma-separated, e.g., nuts, shellfish")
preferred_cuisine = st.text_input("**Preferred Cuisine or Favorite Foods**", "", 
                                 placeholder="e.g., Mediterranean, Asian, Mexican")

st.divider()

# --- Generate Plan Button ---
if st.button("⚡ Generate My Nutrition Plan", use_container_width=True, type="primary"):

    # ✅ Input validation
    if not (10 <= age <= 100):
        st.error("⚠️ Age must be between 10 and 100.")
        st.stop()

    if not (30 <= weight <= 250):
        st.error("⚠️ Weight must be between 30 kg and 250 kg.")
        st.stop()

    if not (100 <= height <= 250):
        st.error("⚠️ Height must be between 100 cm and 250 cm.")
        st.stop()

    with st.spinner("🧠 Analyzing your profile and creating your personalized plan..."):
        # Progress bar for better UX
        progress_bar = st.progress(0)
        for percent_complete in range(100):
            # Simulate processing time
            time.sleep(0.01)
            progress_bar.progress(percent_complete + 1)

        # ✅ Improved prompt with BMI and Budget
        prompt = f"""
        You are a **certified nutrition and diet coach**. Follow these rules carefully:

        ## Role
        - Act as a supportive, knowledgeable coach.
        - Stay within your expertise (nutrition & lifestyle), not medical prescriptions.
        - Provide cost-effective meal suggestions based on the user's budget.

        ## User Profile
        - Age: {age}
        - Gender: {gender}
        - Height: {height} cm ({height_feet} ft {height_inches} in)
        - Weight: {weight} kg
        - BMI: {bmi if bmi else "Not available"} ({bmi_category if bmi else ""})
        - Weekly Food Budget: ${budget} ({budget_level} budget level)
        - Existing Conditions: {existing_conditions if existing_conditions else "None"}
        - Lifestyle: {lifestyle_factors if lifestyle_factors else "Not specified"}
        - Activity Level: {activity_level}
        - Dietary Preference: {food_preferences}
        - Allergies: {allergies if allergies else "None"}
        - Preferred Cuisine/Foods: {preferred_cuisine if preferred_cuisine else "None"}
        - Meals per Day: {meals_per_day}
        - Plan Duration: {plan_days} days
        - Goal: {goal}

        ## Task
        Provide a structured nutrition and lifestyle plan with the following sections:
        1. **Budget Considerations** (how to maximize nutrition within the ${budget}/week budget)
        2. **Suggested Diet Approaches** (tailored to user's profile, explain reasoning)
        3. **Cost-Effective Meal & Snack Ideas** (at least {meals_per_day} meals/snacks per day, for {plan_days} days)
        4. **Budget Shopping Tips** (how to save money while eating healthy)
        5. **Foods to Limit or Avoid** (consider allergies, preferences, conditions)
        6. **General Lifestyle & Nutrition Tips** (practical, sustainable advice)
        7. **Medical Disclaimer**

        ## Important Budget Guidelines
        - For LOW budget (${budget}/week): Focus on affordable staples like beans, lentils, rice, oats, seasonal vegetables, and eggs
        - For MEDIUM budget: Include more variety with chicken, fish, and a wider range of fruits and vegetables
        - For HIGH budget: Can incorporate more premium ingredients like salmon, specialty grains, and organic produce
        - Always suggest cost-saving tips regardless of budget level

        ## Limitations
        - Do NOT provide medical prescriptions or supplements.
        - If information is missing, state assumptions instead of making things up.
        - Keep suggestions realistic, practical, and culturally adaptable.
        - Prioritize affordable, accessible ingredients based on the budget.
        """

        # Call Gemini
        resp = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        # --- Display Results ---
        st.markdown("""
            <div class="success-message">
            ✅ Your personalized nutrition plan is ready!
            </div>
            """, unsafe_allow_html=True)
        
        # Download button for the plan
        st.download_button(
            label="📥 Download Nutrition Plan",
            data=resp.text,
            file_name="my_nutrition_plan.txt",
            mime="text/plain",
            use_container_width=True
        )

        st.markdown("## 🥦 Your Personalized Nutrition Plan")
        
        # Display with nicer formatting
        st.markdown(resp.text)

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #6c757d; font-size: 0.9rem;'>
    <i>Disclaimer: This nutrition advice is generated by AI and should not replace professional medical guidance. 
    Always consult with a healthcare provider before making significant changes to your diet.</i>
    </div>
    """, unsafe_allow_html=True)

# Create a new file: .gitignore
.env
*.env
__pycache__/
*.py[cod]
*$py.class
.Python
build/
dist/
*.egg-info/
venv/
env/
.vscode/
.streamlit/secrets.toml
.DS_Store
Thumbs.db
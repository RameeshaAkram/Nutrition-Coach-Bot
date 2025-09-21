# Create a new file: README.md
# 🥗 Nutrition Coach Bot

A personalized AI-powered nutrition and lifestyle planning application built with Streamlit and Google Gemini AI.

## Features
- Personalized nutrition plans based on user profile
- BMI calculation and health assessment
- Budget-conscious meal planning
- Dietary restrictions and preferences support
- Downloadable nutrition plans

## Installation

1. Clone this repository:
```bash
git clone https://github.com/YOUR_USERNAME/nutrition-coach-bot.git
cd nutrition-coach-bot
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the root directory:
```
GEMINI_API_KEY=your_google_gemini_api_key_here
```

4. Run the application:
```bash
streamlit run app.py
```

## Getting a Gemini API Key
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Copy it to your `.env` file

## Usage
1. Fill out your personal information
2. Set your dietary preferences and budget
3. Click "Generate My Nutrition Plan"
4. Download your personalized plan

## Disclaimer
This app provides AI-generated nutrition advice for educational purposes only. Always consult healthcare professionals before making significant dietary changes.

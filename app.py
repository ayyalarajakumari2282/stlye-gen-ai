import streamlit as st
import google.generativeai as genai
from PIL import Image
import os

# -------------------------------
# CONFIGURE GEMINI API
# -------------------------------
# Replace with your API key
GOOGLE_API_KEY = "AIzaSyCU6Croiip6rAP-yhJ2vF4ZVEcp4x8yLYk"

genai.configure(api_key=GOOGLE_API_KEY)

model = genai.GenerativeModel("gemini-1.5-pro")

# -------------------------------
# STREAMLIT UI
# -------------------------------

st.set_page_config(page_title="AI Fashion Stylist", layout="centered")

st.title("👗 AI-Powered Fashion Styling Advisor")
st.write("Get personalized outfit recommendations using Generative AI!")

# Upload Image
uploaded_image = st.file_uploader("Upload your photo", type=["jpg", "jpeg", "png"])

# User Inputs
gender = st.selectbox("Select Gender", ["Male", "Female", "Other"])
occasion = st.selectbox("Select Occasion", ["Casual", "Formal", "Business", "Party", "Wedding"])
season = st.selectbox("Select Season", ["Summer", "Winter", "Spring", "Autumn"])
style_preference = st.text_input("Describe your style preference (e.g., minimalist, trendy, traditional)")

generate_button = st.button("Generate Styling Advice")

# -------------------------------
# GENERATE RESPONSE
# -------------------------------

if generate_button:

    if uploaded_image is not None:
        image = Image.open(uploaded_image)
        st.image(image, caption="Uploaded Image", use_column_width=True)

        with st.spinner("Analyzing image and generating recommendations..."):

            prompt = f"""
            You are a professional fashion stylist.

            Analyze the uploaded image and provide:
            1. Personalized outfit recommendations
            2. Suitable color palette suggestions
            3. Accessories recommendations
            4. Trend-aware styling advice
            5. Explanation why these styles suit the person

            Details:
            Gender: {gender}
            Occasion: {occasion}
            Season: {season}
            Style Preference: {style_preference}

            Provide structured and clear output.
            """

            response = model.generate_content([prompt, image])

            st.subheader("✨ AI Styling Recommendations")
            st.write(response.text)

    else:
        st.warning("Please upload an image first.")


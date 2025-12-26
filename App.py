import streamlit as st
import google.generativeai as genai
from PIL import Image

# 1. Connect to the Gemini API
genai.configure(api_key="PASTE_YOUR_KEY_HERE")

# 2. Design the Website Layout
st.set_page_config(page_title="Fridge-Zero")
st.header("🥗 Fridge-Zero AI")

uploaded_file = st.file_uploader("Upload a photo of your ingredients...", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    # Display the photo the user uploaded
    image = Image.open(uploaded_file)
    st.image(image, caption='What we found in your kitchen...', use_column_width=True)
    
    submit = st.button("Generate My Zero-Waste Meal")

    # 3. Trigger the AI Reasoning
    if submit:
        model = genai.GenerativeModel('gemini-1.5-flash')
        # We send the image AND a text instruction together (Multimodal)
        response = model.generate_content([
            "Identify the food and give me a recipe. Format with bold headers.", 
            image
        ])
        st.subheader("The Chef's Suggestion:")
        st.write(response.text)

import streamlit as st
from huggingface_hub import InferenceClient
import io
from PIL import Image

# --- PAGE CONFIG ---
st.set_page_config(page_title="My AI Artist", page_icon="🎨", layout="centered")

# --- HEADER ---
st.title("🎨 My AI Art Generator")
st.caption("Powered by Stable Diffusion XL")

# --- SECRET MANAGEMENT ---
# This checks if the key is in the Cloud Vault. If not, it asks you to type it.
if "HF_TOKEN" in st.secrets:
    api_key = st.secrets["HF_TOKEN"]
else:
    api_key = st.text_input("Enter Hugging Face Token:", type="password")
    st.caption("Get your token at huggingface.co/settings/tokens")

# --- MAIN APP ---
prompt = st.text_area("Describe your image:", "A futuristic cyberpunk city with neon lights, 8k resolution", height=100)

if st.button("✨ Generate Art"):
    if not api_key:
        st.error("I need a Key to paint! 🔑")
        st.stop()
        
    try:
        # 1. Setup
        client = InferenceClient(token=api_key)
        
        # 2. Generate
        with st.spinner("🎨 Painting... (This takes about 10 seconds)"):
            image = client.text_to_image(
                prompt,
                model="stabilityai/stable-diffusion-xl-base-1.0"
            )
            
            # 3. Show Result
            st.success("Here is your masterpiece!")
            st.image(image, caption=prompt, use_container_width=True)
            
    except Exception as e:
        st.error(f"Error: {e}")
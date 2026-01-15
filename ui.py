import streamlit as st
import time

# Import backend logic
from classifier import classify_learning_mode
from explainer import generate_explanation

# Page configuration
st.set_page_config(page_title="LearnOnce AI", layout="centered")

# Title and description
st.title("📘 LearnOnce AI")
st.write("Adaptive learning using AI with real-life analogies")

# Input fields
subject = st.text_input("Enter subject")
topic = st.text_input("Enter topic")
level = st.selectbox(
    "Select level",
    ["school", "college", "beginner"]
)

# Generate button logic
if st.button("Generate"):
    if not topic:
        st.warning("Please enter a topic.")
    else:
        # Prepare input dictionary (same format as CLI)
        user_input = {
            "subject": subject,
            "topic": topic,
            "level": level
        }

        # Classify learning mode
        learning_mode = classify_learning_mode(user_input)

        # Display learning mode
        st.subheader("Learning Mode")
        st.write(learning_mode)

        # Generate explanation safely
        st.subheader("Explanation")
        with st.spinner("Thinking with Granite AI..."):
            try:
                explanation = generate_explanation(user_input, learning_mode)

                # Render explanation with Markdown + LaTeX support
                st.markdown(explanation, unsafe_allow_html=True)

            except Exception:
                st.error(
                    "AI service is temporarily busy. "
                    "Please wait a few seconds and try again."
                )

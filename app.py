import streamlit as st

# Set page config
st.set_page_config(
    page_title="Echo App",
    page_icon="",
    layout="centered"
)

# Main title
st.title(" Echo App")
st.markdown("A simple app that repeats back whatever you type!")

# Create input field
user_input = st.text_input(
    "Enter your message:",
    placeholder="Type something here...",
    help="This text will be echoed back to you"
)

# Display the echoed message
if user_input:
    st.success("Echo:")
    st.write(f"**{user_input}**")
    
    # Add some fun styling
    st.markdown("---")
    st.markdown("###  Your message has been echoed!")
    
    # Show character count
    st.caption(f"Character count: {len(user_input)}")
else:
    st.info(" Enter some text above to see the echo effect!")

# Add a sidebar with app info
with st.sidebar:
    st.header("About")
    st.markdown("""
    This is a simple echo application built with Streamlit.
    
    **Features:**
    - Takes user input
    - Repeats it back
    - Shows character count
    - Clean, responsive design
    
    **Built with:**
    - Python
    - Streamlit
    - Deployed on Streamlit Cloud
    """)
    
    st.markdown("---")
    st.markdown("Made with  using Streamlit")

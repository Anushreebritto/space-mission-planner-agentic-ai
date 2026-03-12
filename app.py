import streamlit as st

st.set_page_config(
    page_title="AI Space Mission Planner",
    page_icon="🚀",
    layout="wide"
)

# ------------------- SPACE THEME -------------------

st.markdown("""
<style>

.stApp {
background: linear-gradient(to bottom,#020111,#000000);
color:white;
}

h1,h2,h3 {
color:#00e5ff;
}

.main-title {
text-align:center;
font-size:60px;
font-weight:bold;
margin-top:100px;
}

.subtitle {
text-align:center;
font-size:22px;
color:#cfd8dc;
}

.launch-btn{
display:flex;
justify-content:center;
margin-top:40px;
}

</style>
""", unsafe_allow_html=True)

# ------------------- LANDING PAGE -------------------

st.markdown('<div class="main-title">🚀 AI Space Mission Planner</div>', unsafe_allow_html=True)

st.markdown('<div class="subtitle">Autonomous Multi-Agent Mission Planning System</div>', unsafe_allow_html=True)

st.write("")
st.write("")
st.write("")

col1,col2,col3 = st.columns([1,2,1])

with col2:
    st.image("https://upload.wikimedia.org/wikipedia/commons/e/e5/NASA_logo.svg", width=200)

st.write("")
st.write("")

st.markdown("""
### 🌌 System Overview

This platform simulates an **AI-driven space mission planning system** inspired by real aerospace mission design workflows.

The system integrates multiple intelligent agents:

- 🧠 Mission Planning Agent  
- ⛽ Fuel Optimization Agent  
- 👨‍🚀 Crew Assignment Agent  
- ⚠ Risk Assessment Agent  

Together they evaluate mission feasibility, resource requirements, and operational risks.
""")

st.write("")
st.write("")

st.success("Use the sidebar to navigate to the Mission Dashboard →")
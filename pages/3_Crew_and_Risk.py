import streamlit as st
import random

st.title("👨‍🚀 Crew & Risk Management")

crew_size = st.slider("Crew Members",1,10,4)

experience = st.selectbox(
"Crew Experience Level",
["Low","Medium","High"]
)

def crew_risk(crew,experience):

    risk=random.randint(20,50)

    if crew>6:
        risk+=15

    if experience=="Low":
        risk+=20

    return risk

if st.button("Analyze Crew Risk"):

    risk=crew_risk(crew_size,experience)

    st.metric("Crew Risk Score",f"{risk}%")

    if risk<40:
        st.success("Crew Risk Acceptable")

    elif risk<70:
        st.warning("Moderate Risk")

    else:
        st.error("High Risk")
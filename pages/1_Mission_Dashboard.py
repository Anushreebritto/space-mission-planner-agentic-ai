import streamlit as st
import random

st.title("🛰 Mission Planning Dashboard")

st.write("Configure mission parameters and run AI analysis.")

destination = st.selectbox(
    "Destination",
    ["Mars","Moon","Europa","Titan","Asteroid Belt"]
)

duration = st.slider(
    "Mission Duration (days)",
    30,
    900,
    300
)

crew = st.slider(
    "Crew Size",
    1,
    10,
    4
)

launch = st.button("🚀 Run Mission Planning")

def fuel_agent(duration):
    return duration * random.randint(6,9)

def risk_agent(duration,crew):
    risk=random.randint(20,60)

    if duration>500:
        risk+=15

    if crew>6:
        risk+=10

    return min(risk,100)

def mission_agent(risk):

    if risk<40:
        return "Mission Approved"

    elif risk<70:
        return "Mission Needs Review"

    else:
        return "Mission Rejected"

if launch:

    fuel=fuel_agent(duration)
    risk=risk_agent(duration,crew)
    decision=mission_agent(risk)

    col1,col2,col3=st.columns(3)

    with col1:
        st.metric("Fuel Required",f"{fuel} units")

    with col2:
        st.metric("Risk Score",f"{risk}%")

    with col3:
        st.metric("Mission Decision",decision)

    st.success("AI Agents Completed Mission Evaluation")
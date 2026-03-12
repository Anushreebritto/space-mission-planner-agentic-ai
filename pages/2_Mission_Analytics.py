import streamlit as st
import pandas as pd
import numpy as np

st.title("📊 Mission Analytics")

data = pd.DataFrame({
"Mission":[1,2,3,4,5],
"Fuel":[2000,2400,1800,3000,2600],
"Risk":[40,60,35,75,55]
})

st.subheader("Historical Mission Data")

st.dataframe(data)

st.subheader("Fuel Consumption Trend")

st.line_chart(data["Fuel"])

st.subheader("Risk Distribution")

st.bar_chart(data["Risk"])
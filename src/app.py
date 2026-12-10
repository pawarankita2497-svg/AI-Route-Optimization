import streamlit as st

# Page configuration
st.set_page_config(
	page_title="AI Route Optimization",
	page_icon="🚚",
	layout="wide",
)

# Main heading
st.title("🚚 AI Route Optimization & Delivery Failure Predictor")
st.write("Find the best delivery route and predict possible delivery failures.")

st.divider()

# Sidebar
st.sidebar.header("Delivery Details")

locations = ["Location A", "Location B", "Location C"]
start_location = st.sidebar.selectbox("Starting Location", locations)
destination = st.sidebar.selectbox("Destination", locations)

# Route optimization section
st.header("📍 Route Optimization")

if st.button("Find Best Route"):
	if start_location == destination:
		st.warning("Please select two different locations.")
	else:
		st.info("Route optimization module will be connected here.")

st.divider()

# Machine learning section
st.header("🤖 Delivery Failure Prediction")
st.info("Machine learning prediction model will be connected here.")

st.divider()
st.caption("AI Route Optimization Project | Capstone Project")

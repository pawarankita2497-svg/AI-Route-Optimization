import streamlit as st
from route_optimizer import optimize_route
from train_model import model
import pandas as pd
import folium
from streamlit_folium import st_folium
import requests



def get_road_route(route_locations, locations_map):
    coordinates = ";".join(
        f"{locations_map[loc][1]},{locations_map[loc][0]}"
        for loc in route_locations
    )

    url = (
        f"https://router.project-osrm.org/route/v1/driving/"
        f"{coordinates}?overview=full&geometries=geojson"
    )

    response = requests.get(url, timeout=15)
    response.raise_for_status()

    data = response.json()

    if data["code"] == "Ok" and data["routes"]:
        road = data["routes"][0]

        road_coordinates = road["geometry"]["coordinates"]

        coordinates_list = [
            [latitude, longitude]
            for longitude, latitude in road_coordinates
        ]

        distance_km = road["distance"] / 1000
        duration_minutes = road["duration"] / 60

        return coordinates_list, distance_km, duration_minutes

    return None, None, None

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

locations = [
    "CSMT",
    "Mulund",
    "Thane",
    "Ghatkopar",
    "Vikhroli",
    "Diva"
]

start_location = st.sidebar.selectbox(
    "Starting Location", locations
)

destination = st.sidebar.selectbox(
    "Destination", locations
)
# Route optimization section
st.header("📍 Route Optimization")

if st.button("Find Best Route"):
    if start_location == destination:
        st.warning("Please select two different locations.")
    else:
        start = start_location.replace("Location ", "")
        end = destination.replace("Location ", "")

        route, distance = optimize_route(start, end)

        st.success("Best Route Found!")
        st.write("Route:", " → ".join(route))
        st.write("Total Distance:", distance, "km")
        


# Machine learning section
st.header("🤖 Delivery Failure Prediction")

distance = st.number_input(
    "Delivery Distance (km)", min_value=1, max_value=500, value=10
)

traffic = st.selectbox(
    "Traffic Level", [1, 2, 3, 4],
    format_func=lambda x: {
        1: "Low", 2: "Moderate", 3: "High", 4: "Very High"
    }[x]
)

weather = st.selectbox(
    "Weather Condition", [1, 2, 3, 4],
    format_func=lambda x: {
        1: "Clear", 2: "Cloudy", 3: "Rainy", 4: "Stormy"
    }[x]
)

# Live Delivery Risk Chart
st.subheader("📊 Live Delivery Risk")

live_input = pd.DataFrame(
    [[distance, traffic, weather]],
    columns=["distance", "traffic", "weather"]
)

probabilities = model.predict_proba(live_input)[0]

failure_probability = probabilities[
    list(model.classes_).index(1)
]

success_probability = probabilities[
    list(model.classes_).index(0)
]

risk_chart = pd.DataFrame(
    {
        "Probability (%)": [
            success_probability * 100,
            failure_probability * 100
        ]
    },
    index=["Delivery Success", "Delivery Failure"]
)

st.bar_chart(risk_chart)



if st.button("Predict Delivery Failure"):
    input_data = pd.DataFrame(
        [[distance, traffic, weather]],
        columns=["distance", "traffic", "weather"]
    )

    prediction = model.predict(input_data)[0]

    probabilities = model.predict_proba(input_data)[0]
    failure_probability = probabilities[
        list(model.classes_).index(1)
    ]

    risk_percentage = failure_probability * 100

    st.subheader("📊 Delivery Risk Dashboard")

    st.metric(
        "Failure Probability",
        f"{risk_percentage:.1f}%"
    )

    st.progress(float(failure_probability))

    if risk_percentage < 30:
        st.success("🟢 Low Delivery Failure Risk")

    elif risk_percentage < 60:
        st.warning("🟡 Medium Delivery Failure Risk")

    else:
        st.error("🔴 High Delivery Failure Risk")

    if prediction == 1:
        st.write("⚠️ Delivery Failure Predicted")
    else:
        st.write("✅ Delivery is Likely to Succeed")

    st.divider()

    st.subheader("📋 Delivery Summary Report")

    st.write("Starting Location:", start_location)
    st.write("Destination:", destination)
    st.write("Delivery Distance:", distance, "km")
    st.write("Traffic Level:", traffic)
    st.write("Weather Level:", weather)
    st.write("Failure Probability:", f"{risk_percentage:.1f}%")
    st.write("Prediction:", "Failure" if prediction == 1 else "Success")
    report = pd.DataFrame({
        "Starting Location": [start_location],
        "Destination": [destination],
        "Distance (km)": [distance],
        "Traffic Level": [traffic],
        "Weather": [weather],
        "Failure Probability (%)": [round(risk_percentage, 2)],
        "Prediction": ["Failure" if prediction == 1 else "Success"]
    })

    csv = report.to_csv(index=False)

    st.download_button(
        label="📥 Download Delivery Report",
        data=csv,
        file_name="delivery_report.csv",
        mime="text/csv"
    )

st.header("🗺️ Delivery Location Map")

# Real Mumbai location coordinates
locations_map = {
    "CSMT": [18.9398, 72.8355],
    "Mulund": [19.1726, 72.9565],
    "Thane": [19.1860, 72.9750],
    "Ghatkopar": [19.0865, 72.9081],
    "Vikhroli": [19.1111, 72.9281],
    "Diva": [19.1867, 73.0419]
}
delivery_map = folium.Map(
    location=[19.12, 72.94],
    zoom_start=11
)

# Add all location markers
for location, coordinates in locations_map.items():
    folium.Marker(
        coordinates,
        popup=f"Location {location}",
        tooltip=f"Location {location}"
    ).add_to(delivery_map)

# Highlight optimized road route
start = start_location.replace("Location ", "")
end = destination.replace("Location ", "")

if start != end:
    best_route, total_distance = optimize_route(start, end)

    try:
        road_coordinates, road_distance, travel_time = get_road_route(
            best_route, locations_map
        )

        if road_coordinates:
            folium.PolyLine(
                road_coordinates,
                color="red",
                weight=6,
                opacity=1.0,
                tooltip="Optimized Road Route"
            ).add_to(delivery_map)

            delivery_map.fit_bounds(road_coordinates)

            st.subheader("🚚 Estimated Delivery Details")
            st.write("Optimized Route:", " → ".join(best_route))
            st.write("Road Distance:", round(road_distance, 2), "km")
            st.write("Estimated Travel Time:", round(travel_time), "minutes")

        else:
            st.warning("Could not find a road route.")

    except requests.RequestException:
        st.warning("Road routing is temporarily unavailable.")

else:
    st.warning("Please select two different locations.")
    
st_folium(delivery_map, width=700, height=450)
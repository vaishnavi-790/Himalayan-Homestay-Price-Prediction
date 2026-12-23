
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("model/decision_tree_model.pkl")

st.set_page_config(
    page_title="Himalayan Homestay Price Prediction",
    page_icon="🏔️",
    layout="wide"
)

st.title("🏔️ Himalayan Homestay Price Prediction")
st.write("Predict the estimated price of a homestay per night.")

st.subheader("Enter Homestay Details")

col1, col2 = st.columns(2)

with col1:
    location = st.selectbox(
        "Location",
        ["Manali", "Kasol", "Shimla", "Dharamshala", "Bir", "Tirthan Valley"]
    )

    altitude = st.number_input("Altitude (metres)", 500, 5000, 2050)
    distance_market = st.number_input("Distance to Market (km)", 0.1, 20.0, 2.0)
    distance_spot = st.number_input("Distance to Tourist Spot (km)", 0.1, 30.0, 3.0)
    room_size = st.number_input("Room Size (sq. ft.)", 100, 500, 300)
    guests = st.number_input("Number of Guests", 1, 6, 3)

with col2:
    balcony = st.selectbox("Has Balcony?", ["Yes", "No"])
    wifi = st.selectbox("Has WiFi?", ["Yes", "No"])
    heating = st.selectbox("Has Heating?", ["Yes", "No"])
    mountain_view = st.selectbox("Mountain View?", ["Yes", "No"])
    season = st.selectbox("Season", ["Summer", "Winter", "Monsoon"])
    weekend = st.selectbox("Weekend?", ["Yes", "No"])
    rating = st.slider("Customer Rating", 2.5, 5.0, 4.5, 0.1)

if st.button("Predict Homestay Price"):
    input_data = pd.DataFrame({
        "Location": [location],
        "Altitude_m": [altitude],
        "Distance_to_Market_km": [distance_market],
        "Distance_to_Tourist_Spot_km": [distance_spot],
        "Room_Size_sqft": [room_size],
        "Number_of_Guests": [guests],
        "Has_Balcony": [1 if balcony == "Yes" else 0],
        "Has_Wifi": [1 if wifi == "Yes" else 0],
        "Has_Heating": [1 if heating == "Yes" else 0],
        "Mountain_View": [1 if mountain_view == "Yes" else 0],
        "Season": [season],
        "Weekend": [1 if weekend == "Yes" else 0],
        "Customer_Rating": [rating]
    })

    prediction = model.predict(input_data)[0]

    st.success(
        f"Estimated Homestay Price: ₹{prediction:,.2f} per night"
    )

    st.info("This is a model-based estimate, not a guaranteed market price.")

# app.py
import streamlit as st
import folium
from streamlit_folium import st_folium

from config import MAP_LAT, MAP_LON
from simulation import create_vehicles
from utils import get_icon

st.set_page_config(layout="wide")
st.title("🚦 Multi-Agent Traffic System")

# Initialize vehicles
if "vehicles" not in st.session_state:
    st.session_state.vehicles = create_vehicles(MAP_LAT, MAP_LON)

# Traffic signal control
if "signal" not in st.session_state:
    st.session_state.signal = "RED"

if st.button("Change Signal"):
    st.session_state.signal = "GREEN" if st.session_state.signal == "RED" else "RED"

signal = st.session_state.signal
st.write(f"Traffic Signal: **{signal}**")

# Map centered on average vehicle position
avg_lat = sum(v.lat for v in st.session_state.vehicles) / len(st.session_state.vehicles)
avg_lon = sum(v.lon for v in st.session_state.vehicles) / len(st.session_state.vehicles)
m = folium.Map(location=[avg_lat, avg_lon], zoom_start=16)

# Move vehicles and add markers
for v in st.session_state.vehicles:
    v.move(signal)
    icon_path = get_icon(v.vtype)
    folium.Marker(
        [v.lat, v.lon],
        popup=f"{v.vtype}-{v.vid}",
        icon=folium.CustomIcon(icon_image=icon_path, icon_size=(30, 30))
    ).add_to(m)

# Show map
st_folium(m, width=800, height=600)

# Optional: show vehicle counts
from collections import Counter
counts = Counter([v.vtype for v in st.session_state.vehicles])
st.write("Vehicle counts:", dict(counts))
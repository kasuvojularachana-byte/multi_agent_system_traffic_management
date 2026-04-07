# simulation.py
import random
from config import NUM_VEHICLES

class TrafficSignal:
    """Traffic signal class to toggle state."""
    def __init__(self):
        self.state = "RED"

    def change(self):
        self.state = "GREEN" if self.state == "RED" else "RED"


class Vehicle:
    """Vehicle agent class."""
    def __init__(self, vid, vtype, lat, lon):
        self.vid = vid
        self.vtype = vtype
        self.lat = lat
        self.lon = lon

    def move(self, signal):
        """Move vehicle only if the signal is GREEN."""
        if signal == "GREEN":
            speed = {"bike": 0.0002, "car": 0.0005, "auto": 0.0003}
            self.lat += random.uniform(0, speed[self.vtype])
            self.lon += random.uniform(0, speed[self.vtype])


def create_vehicles(lat, lon):
    """Create a list of Vehicle instances."""
    types = ["bike", "car", "auto"]
    vehicles = []
    for i in range(NUM_VEHICLES):
        vtype = random.choice(types)
        vehicles.append(Vehicle(i, vtype, lat, lon))
    return vehicles
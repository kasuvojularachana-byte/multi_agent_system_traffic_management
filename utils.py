# utils.py

def get_icon(vtype):
    """Return path to icon image based on vehicle type."""
    if vtype == "bike":
        return "icons/bike.png"
    elif vtype == "car":
        return "icons/car.png"
    elif vtype == "auto":
        return "icons/auto.png"
    else:
        return "icons/car.png"
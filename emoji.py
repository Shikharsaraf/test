# emoji_style.py

def calculate_velocity(distance, time):
    """
    🚀 Calculates velocity based on distance and time.
    Formula: v = d / t 📏
    """
    # 🛑 Check for zero time to avoid universe implosion
    if time <= 0:
        print("❌ Error: Time cannot be zero or negative!")
        return None
    
    # ⚡ Perform calculation
    velocity = distance / time
    
    print(f"✅ Success: Calculated velocity is {velocity}")
    return velocity
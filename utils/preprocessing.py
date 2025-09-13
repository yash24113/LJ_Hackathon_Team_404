def preprocess_data(data):
    """Simple preprocessing function"""
    return [
        data.get('ph_level', 7.0),
        data.get('humidity', 60),
        data.get('sunlight_hours', 8),
        data.get('temperature', 25)
    ]

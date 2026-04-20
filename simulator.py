import random

def generate_users():
    return random.randint(5, 50)

def generate_priority():
    return random.choice([1, 2, 3])

def generate_traffic_type():
    return random.choice(["video", "gaming", "browsing"])
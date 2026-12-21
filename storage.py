import json
import os
 
DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "inventory.json")
 
 
def initialize_data():
 
    os.makedirs(DATA_DIR, exist_ok=True)
 
    if not os.path.exists(DATA_FILE):
 
        data = {
            "products": {
                "P101": {
                    "name": "Chicken",
                    "minimum_stock": 20,
                    "batches": [
                        {
                            "id": "B101",
                            "quantity": 10,
                            "expiry": "15-12-2026"
                        },
                        {
                            "id": "B102",
                            "quantity": 20,
                            "expiry": "20-12-2026"
                        },
                        {
                            "id": "B103",
                            "quantity": 5,
                            "expiry": "10-12-2026"
                        }
                    ]
                },
                "P102": {
                    "name": "Potato",
                    "minimum_stock": 15,
                    "batches": [
                        {
                            "id": "B201",
                            "quantity": 30,
                            "expiry": "25-12-2026"
                        }
                    ]
                }
            },
            "transactions": [],
            "disposal_log": []
        }
 
        save_data(data)
 
 
def load_data():
 
    with open(DATA_FILE, "r") as file:
        return json.load(file)
 
 
def save_data(data):
 
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)
def rent_vehicle(drivers_db, fleet_catalog, driver_id, model, days):
    if driver_id not in drivers_db:
        raise KeyError("Driver not found")
    
    if model not in fleet_catalog:
        raise KeyError("Vehicle model unavailable")
    
    if type(days) != int or days < 1:
        raise ValueError("Days must be positive integer")
    
    rate = fleet_catalog[model]["rate"]
    total_cost = days * rate
    
    age = drivers_db[driver_id]["age"]
    if age < 25:
        total_cost += fleet_catalog[model]["surcharge"]
    
    if drivers_db[driver_id]["credit"] < total_cost:
        raise ValueError("Credit limit exceeded")
    
    drivers_db[driver_id]["credit"] -= total_cost
    return float(total_cost)

def process_rentals(drivers_db, fleet_catalog, rental_list):
    total_profit = 0.0
    rejected_requests = 0
    
    for d_id, model, day in rental_list:
        try:
            cost = rent_vehicle(drivers_db, fleet_catalog, d_id, model, day)
            total_profit += cost
        except Exception as e:
            print("Rental Error for", d_id + ":", e)
            rejected_requests += 1
            
    return {"total_profit": total_profit, "rejected_requests": rejected_requests}
    
    
fleet = {
    "Sedan": {"rate": 50.0, "surcharge": 25.0},
    "SUV":   {"rate": 80.0, "surcharge": 40.0}
}

# Format: {DriverID: {"credit": float, "age": int}}
drivers = {
    "D1": {"credit": 200.0, "age": 30}, # No surcharge
    "D2": {"credit": 100.0, "age": 20}  # Pays surcharge
}

rentals = [
    ("D1", "Sedan", 3),    # Valid. Cost: 150. Rem: 50.
    ("D2", "Sedan", 2),    # Error: Cost (50*2)+25 = 125 > 100.
    ("D1", "Truck", 1),    # Error: Vehicle model unavailable.
    ("D1", "Sedan", -1),   # Error: Days must be positive.
    ("D9", "SUV", 1)       # Error: Driver not found.
]
print(process_rentals(drivers, fleet, rentals))   
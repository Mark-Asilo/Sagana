class IrrigationSchedule:
    def __init__(self, farmer, zone, crop, pump_hours, energy_source, rain_forecast_mm):
        self.farmer = farmer
        self.zone = zone
        self.crop = crop
        self.pump_hours = pump_hours
        self.energy_source = energy_source
        self.rain_forecast_mm = rain_forecast_mm

    # Method 1: Estimate water pumped in cubic meters (assuming ~45 m³/hr pump rate)
    def estimated_water_m3(self):
        return self.pump_hours * 45.0

    # Method 2: Business rule enforcement
    # Refuses pump booking if duration exceeds 4 hrs (fair-turn sharing limit)
    # or if heavy rain (>= 10mm) makes irrigation unnecessary
    def can_irrigate(self):
        if self.pump_hours <= 0 or self.pump_hours > 4:
            return False
        if self.rain_forecast_mm >= 10:
            return False
        return True

    # Nicely formatted string representation
    def __str__(self):
        return (
            f"SAGANA Schedule [{self.zone}] - Farmer: {self.farmer} | "
            f"Crop: {self.crop} | Pump: {self.pump_hours}h ({self.energy_source}) | "
            f"Est. Water: {self.estimated_water_m3():.1f} m³"
        )

    # Dictionary representation
    def to_dict(self):
        return {
            "farmer": self.farmer,
            "zone": self.zone,
            "crop": self.crop,
            "pump_hours": self.pump_hours,
            "energy_source": self.energy_source,
            "rain_forecast_mm": self.rain_forecast_mm,
            "estimated_water_m3": self.estimated_water_m3(),
            "can_irrigate": self.can_irrigate(),
        }


# 3. Create six objects in a list based on SAGANA pilot site & members
schedules = [
    IrrigationSchedule("Asilo", "Zone 3", "Palay", 3.0, "Solar", 2.0),
    IrrigationSchedule("Crisologo", "Zone 4", "Mais", 6.0, "Wind", 0.0),   # Invalid: exceeds 4-hour fair-turn limit
    IrrigationSchedule("Ruzgal", "Zone 3", "Palay", 2.5, "Solar", 15.0),   # Invalid: heavy rain forecast (>= 10mm)
    IrrigationSchedule("Siochi", "Zone 4", "Mais", 4.0, "Wind", 5.0),      # Valid: exactly at the 4-hour limit
    IrrigationSchedule("Su", "Zone 5", "Palay", 2.0, "Solar", 0.0),
    IrrigationSchedule("Tania", "Zone 5", "Mais", 5.0, "Solar", 12.0),     # Invalid: over 4 hours and heavy rain
]

# Loop over the list and print each with an f-string and as a dictionary
print("=== SAGANA IRRIGATION SCHEDULES ===")
for sched in schedules:
    print(f"Summary: {sched}")
    print(f"Dict:    {sched.to_dict()}\n")

# 4. Test the rule with one valid and one invalid case
print("=== SAGANA RULE VALIDATION TESTS ===")
valid_sched = schedules[0]    # Zone 3, 3.0 hrs, 2.0mm rain -> Valid (True)
invalid_sched = schedules[1]  # Zone 4, 6.0 hrs -> Invalid (False)

print(
    f"Valid Case ({valid_sched.farmer} - {valid_sched.zone}, "
    f"{valid_sched.pump_hours}h, rain={valid_sched.rain_forecast_mm}mm): "
    f"Approved? {valid_sched.can_irrigate()}"
)
print(
    f"Invalid Case ({invalid_sched.farmer} - {invalid_sched.zone}, "
    f"{invalid_sched.pump_hours}h, rain={invalid_sched.rain_forecast_mm}mm): "
    f"Approved? {invalid_sched.can_irrigate()}"
)


# 5. Search and filter: return only the schedules that match a condition
# `condition` is a function that takes one schedule and returns True or False
def filter_schedules(schedules, condition):
    return [sched for sched in schedules if condition(sched)]


print("\n=== SAGANA SEARCH AND FILTER ===")
searches = {
    "Zone 3 schedules": lambda s: s.zone == "Zone 3",
    "Approved schedules": lambda s: s.can_irrigate(),
    "Farmer name contains 'cris'": lambda s: "cris" in s.farmer.lower(),
    "Zone 6 schedules (no match)": lambda s: s.zone == "Zone 6",
}
for label, condition in searches.items():
    matches = filter_schedules(schedules, condition)
    print(f"{label}: {len(matches)} found")
    for sched in matches:
        print(f"  - {sched}")
